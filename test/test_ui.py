# -*- coding: utf-8 -*-
"""Tests of lists, login and downloads without enigma2: single classes and
functions are taken from the modules and get small stand-ins for enigma2."""
from __future__ import print_function

import ast
import io
import os
import re
from copy import copy
from threading import Thread

import pytest

SOURCE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'YouTube')


def load(module, wanted, **names):
	""" Execute only the wanted classes and functions of a module """
	path = os.path.join(SOURCE, module)
	with io.open(path, encoding='utf-8') as source:
		tree = ast.parse(source.read().encode('utf-8'))
	tree.body = [node for node in tree.body if getattr(node, 'name', '') in wanted]
	names.setdefault('_', lambda text: text)
	names.update(os=os, re=re, copy=copy, Thread=Thread, print=lambda *args: None)
	exec(compile(tree, path, 'exec'), names)
	return names


class Value:
	def __init__(self, value):
		self.value = value
		self.saved = None

	def save(self):
		self.saved = self.value


class Config:
	class plugins:
		class YouTube:
			pass


class Screen(object):
	def __init__(self, session=None):
		self.session = session


class Session:
	def __init__(self):
		self.opened = []

	def open(self, screen, *args, **kwargs):
		self.opened.append(args)


class Timer:
	def __init__(self):
		self.callback = []
		self.timeout = self
		self.active = False

	def start(self, msec, single=False):
		self.active = True

	def stop(self):
		self.active = False


MESSAGE = type('MessageBox', (), {'TYPE_INFO': 1})


@pytest.fixture
def main():
	""" The main screen without its widgets """
	names = load('YouTubeUi.py', ('YouTubeMain', 'cut_text'), Screen=Screen, screenwidth=720, FLAGS='',
		config=Config, MessageBox=MESSAGE, RECENT_THREADS=8)
	screen = names['YouTubeMain'].__new__(names['YouTubeMain'])
	screen.session = Session()
	screen.search_result = '24'
	screen.setEntryList = lambda: None
	return screen


def test_closed_without_attributes(main):
	""" enigma2 deletes all attributes of a closed screen """
	main.closed = False
	main.__dict__.clear()
	assert main.closed


def test_page_range_not_added_twice(main):
	""" Also when the translation starts with one space """
	main.yts = [{'title': 'T' * 50}]
	answer = {'pageInfo': {'totalResults': 100}}
	main.setSearchResults(answer)
	first = main.yts[0]['title']
	main.setSearchResults(answer)
	assert main.yts[0]['title'] == first == 'T' * 40 + '  (1-24 of 100)'


class ListWidget:
	index = 3

	def updateList(self, entries):
		self.entries = entries


@pytest.fixture
def with_list(main):
	main.widget = ListWidget()
	type(main).__getitem__ = lambda self, name: self.widget
	return main


def test_failed_page_keeps_the_list(with_list):
	page = {'title': 'x  (1-24 of 100)', 'name': 'x', 'list': 'playlist', 'action': 'playlist', 'entry_list': [1]}
	with_list.yts = [page, {'list': 'main'}]
	opened = []
	with_list.screenCallback = lambda text, action, **level: opened.append(text)
	with_list.usePageToken('token', 25)
	assert opened == ['x']
	with_list.yts[0]['list'] = 'playlist'
	with_list.createEntryList = lambda: None
	with_list.splitTimerStop()
	assert with_list.yts == [page, {'list': 'main'}]
	assert page['index'] == 3
	with_list.usePageToken('token', 25)
	with_list.yts[0]['list'] = 'playlist'
	with_list.createEntryList = lambda: [2]
	with_list.splitTimerStop()
	assert with_list.yts[0]['entry_list'] == [2]
	assert 'page_before' not in with_list.yts[0]


def test_thumbnail_of_a_repeated_video(with_list):
	with_list.thumbnails = {'a': 'picture'}
	with_list.yts = [{'entry_list': [('a', 'url', None, 1), ('b', 'url', None, 2), ('a', 'url', None, 3)]}]
	with_list.updateThumbnails('a')
	assert [entry[2] for entry in with_list.widget.entries] == ['picture', None, 'picture']


def test_videos_of_many_playlists(main):
	def videos(playlist, get_page_token, with_date):
		if playlist == 5:
			raise ValueError
		return [(playlist, 'id')]
	main.videoIdFromPlaylist = videos
	assert sorted(main.videosOfPlaylists(range(30))) == [(n, 'id') for n in range(30) if n != 5]
	assert main.videosOfPlaylists([]) == []


def test_cut_text():
	cut_text = load('YouTubeUi.py', ('cut_text',))['cut_text']
	text = u'\u041f\u0440\u0438\u0432\u0435\u0442'
	if str is bytes:  # python 2: utf-8 str
		assert cut_text(text.encode('utf-8'), 3) == text[:3].encode('utf-8')
	else:
		assert cut_text(text, 3) == text[:3]


class OAuth:
	answers = []
	retry_interval = 5

	def get_user_code(self):
		return 'url', 'code'

	def get_new_token(self):
		return self.answers.pop(0)


class Box:
	""" The code message, enigma2 calls the callback after close() """
	closing = False

	def close(self):
		self.closing = True


@pytest.fixture
def setup(monkeypatch):
	import sys
	import types
	module = types.ModuleType('YouTubeTest.OAuth')
	module.OAuth = OAuth
	package = types.ModuleType('YouTubeTest')
	package.__path__ = []
	monkeypatch.setitem(sys.modules, 'YouTubeTest', package)
	monkeypatch.setitem(sys.modules, 'YouTubeTest.OAuth', module)
	Config.plugins.YouTube.login = Value(True)
	Config.plugins.YouTube.refreshToken = Value('')

	class ConfigListScreen(object):
		def cancelConfirm(self, result):
			self.cancelled = result

	names = load('YouTubeUi.py', ('YouTubeSetup', 'LoginWait'), Screen=Screen, ConfigListScreen=ConfigListScreen,
		config=Config, MessageBox=MESSAGE, eTimer=Timer, ERROR_WARNING='error', __package__='YouTubeTest',
		__name__='YouTubeTest.YouTubeUi')
	screen = names['YouTubeSetup'].__new__(names['YouTubeSetup'])
	screen.session = Session()
	screen.login = True
	screen.login_failed = False
	screen.mbox = Box()
	screen.login_wait = names['LoginWait'](screen.loginEnded)
	screen.login_wait.start()
	screen.LoginWait = names['LoginWait']
	return screen


def test_login_denied(setup):
	OAuth.answers = [(None, 5), (None, 0)]
	wait = setup.login_wait
	wait.check()
	assert not setup.mbox.closing
	assert setup.LoginWait.running is wait
	wait.check()
	assert setup.mbox.closing
	assert setup.session.opened == []  # enigma2 would crash here
	setup.mboxClosed()
	assert setup.session.opened == [('error', 1)]
	assert not Config.plugins.YouTube.login.value
	assert setup.LoginWait.running is None


def test_login_denied_after_the_message(setup):
	OAuth.answers = [(None, 0)]
	wait = setup.login_wait
	setup.mboxClosed()
	wait.check()
	assert setup.session.opened == [('error', 1)]


def test_login_after_the_setup(setup):
	OAuth.answers = [('token', 0)]
	wait = setup.login_wait
	wait.on_end = None  # YouTubeSetup.cleanup
	wait.check()
	assert Config.plugins.YouTube.refreshToken.saved == 'token'
	assert not setup.mbox.closing


def test_newer_code_ends_the_older_wait(setup):
	wait = setup.login_wait
	setup.LoginWait(None).start()
	assert not wait.timer.active


def test_setup_stays_open(setup):
	setup.login = None
	setup.cancelConfirm(False)
	assert setup.login is True


class Task(object):
	def __init__(self, job, name):
		self.postconditions = []

	def processFinished(self, returncode):
		self.finished = getattr(self, 'finished', []) + [returncode]


@pytest.fixture
def task(tmpdir):
	names = load('YouTubeDownload.py', ('DownloadTask',), Task=Task, ReturncodePostcondition=lambda: 'returncode')

	def create(name, merge_format=None):
		new = names['DownloadTask'](None, 'url', str(tmpdir.join(name)), merge_format)
		tmpdir.join(name).write('x')
		return new
	return create


class Failure:
	def getErrorMessage(self):
		return '403'


@pytest.mark.parametrize('error', ('403', ValueError('403'), Failure()))
def test_failed_download(task, tmpdir, error):
	download = task('a_suburi.mp4', 'mkv')
	tmpdir.join('a.mkv.meta').write('x')
	assert download.postconditions == ['returncode']
	download.downloadFailed(error)
	assert download.finished == [1]
	assert download.log == ['403']
	assert tmpdir.listdir() == []


def test_stopped_download(task):
	""" The errback comes within stop(), no error message """
	download = task('a.mp4')
	download.download = download
	download.stop = lambda: download.downloadFailed('stopped')
	download.abort()
	assert download.finished == [0]


def test_download_not_merged(task, tmpdir):
	download = task('a_suburi.mp4', 'mkv')
	tmpdir.join('a.mkv.meta').write('x')
	download.downloadFinished(None)
	assert sorted(path.basename for path in tmpdir.listdir()) == ['a_suburi.mp4', 'a_suburi.mp4.meta']
