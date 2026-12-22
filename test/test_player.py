# -*- coding: utf-8 -*-
"""Tests of the player class without enigma2: only YouTubePlayer is taken from
YouTubeUi.py and gets small stand-ins for the parts of enigma2 it uses."""
from __future__ import print_function

import ast
import io
import os

import pytest

UI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'YouTube', 'YouTubeUi.py')
SUBURI = '&suburi='
SECOND = 90000


class Timer:
	def __init__(self):
		self.callback = []
		self.timeout = self
		self.active = False

	def start(self, msec, single=False):
		self.active = True

	def stop(self):
		self.active = False

	def fire(self):
		self.active = False
		for callback in self.callback:
			callback()


class Reference:
	def __init__(self, service_type, flags, url):
		self.type = service_type
		self.url = url

	def setName(self, name):
		self.name = name


class Session:
	""" Session, navigation, service and its seek interface in one """

	def __init__(self):
		self.nav = self
		self.played = []
		self.position = [1, 0]
		self.seeks = []
		self.dialog = None
		self.length = [1, 0]

	def getCurrentService(self):
		return self

	def seek(self):
		return self

	def info(self):
		return self

	def getInfoString(self, number):
		return 'error %d' % number

	def getPlayPosition(self):
		return self.position

	def getLength(self):
		return self.length

	def seekTo(self, position):
		self.seeks.append(position)

	def playService(self, service):
		self.position = [1, 0]
		self.played.append(service.url)

	def openWithCallback(self, callback, screen, **kwargs):
		self.dialog = (callback, kwargs)


class MoviePlayer:
	def __init__(self, session, service):
		self.session = session
		self.onClose = []
		self.closed = None
		self.receiver_audio = 0

	def close(self, answer):
		self.closed = answer[1]

	def audioSelection(self):
		self.receiver_audio += 1


class Value:
	def __init__(self, value):
		self.value = value


class Config:
	class plugins:
		class YouTube:
			sponsorBlock = Value(False)
			onMovieEof = Value('repeat')


class Events:
	evStart, evVideoSizeChanged, evTuneFailed, evUser = 0, 1, 2, 100


ERROR = Events.evUser + 12


@pytest.fixture
def player():
	""" Returns a function which opens the player """
	with io.open(UI, encoding='utf-8') as source:
		tree = ast.parse(source.read().encode('utf-8'))
	tree.body = [node for node in tree.body if getattr(node, 'name', '') in ('YouTubePlayer', 'can_seek_dash')]
	events = {}
	names = {
		'MoviePlayer': MoviePlayer, 'eTimer': Timer, 'eServiceReference': Reference, 'iPlayableService': Events,
		'ServiceEventTracker': lambda screen, eventmap: events.update(eventmap), 'InfoBar': type('I', (), {'instance': None}),
		'config': Config, 'SUBURI': SUBURI, '_': lambda text: text, 'ChoiceBox': None, 'MessageBox': None,
		'RESUME_START': 10 * SECOND, 'RESUME_END': 30 * SECOND, 'iServiceInformation': type('S', (), {'sUser': 100}), 'load_positions': list}
	exec(compile(tree, UI, 'exec'), names)

	def open_player(url, saved=None, gst=None, **kwargs):
		names['player_version'] = lambda name: gst or 0
		names['service_type'] = lambda url: (5001 if gst is not None else 5002) if SUBURI in url else 4097
		names['save_positions'] = lambda positions: saved.extend(positions)
		current = ('id', None, None, 'title', '', '', url, None)
		new = names['YouTubePlayer'](Session(), Reference(names['service_type'](url), 0, url), current, **kwargs)
		new.event = lambda event: events[event]()
		return new
	return open_player


def test_fallback_until_it_plays(player):
	p = player('1080', fallback_urls=['720', '480'])
	p.event(Events.evStart)
	p.event(ERROR)
	p.doEofInternal(True)  # the same failure
	assert p.session.played == []  # not within the event
	p.restartTimer.fire()
	assert p.session.played == ['720']
	p.event(Events.evStart)
	p.event(Events.evTuneFailed)
	p.restartTimer.fire()
	assert p.session.played == ['720', '480']
	p.event(Events.evVideoSizeChanged)
	p.doEofInternal(True)
	assert p.closed == 'repeat'


def test_no_fallback_after_the_start(player):
	p = player('1080', fallback_urls=['720'])
	p.session.position = [0, 5 * SECOND]
	p.playingTimer.fire()
	p.event(ERROR)
	p.doEofInternal(True)
	assert not p.restartTimer.active
	assert p.closed == 'repeat'


def test_failing_video_is_not_repeated(player):
	saved = []
	p = player('1080', saved=saved)
	p.seekPosition = 60 * SECOND
	p.event(ERROR)
	assert p.closed is None
	p.doEofInternal(True)
	assert p.closed == 'failed'
	assert saved == ['id', 60 * SECOND]


def test_resume_waits_for_the_picture(player):
	p = player('1080', fallback_urls=['720'])
	p.seekPosition = 60 * SECOND
	p.event(ERROR)
	p.messageBoxCallback(True)
	assert p.session.seeks == []
	p.restartTimer.fire()
	p.event(Events.evVideoSizeChanged)
	assert p.session.seeks == [60 * SECOND]
	p.messageBoxCallback(True)  # now it plays
	assert p.session.seeks == [60 * SECOND] * 2


TRACKS = [('English', 'en'), ('Deutsch', 'de')]


def test_audio_track(player):
	p = player('video' + SUBURI + 'en', fallback_urls=['720'], audio_tracks=TRACKS)
	p.event(Events.evVideoSizeChanged)
	p.session.position = [0, 60 * SECOND]
	p.audioSelection()
	callback, dialog = p.session.dialog
	assert dialog['selection'] == 0
	assert [entry[1] for entry in dialog['list']] == ['en', 'de', None]
	callback(dialog['list'][1])
	p.event(Events.evVideoSizeChanged)  # late event of the old service
	assert p.session.seeks == []
	p.restartTimer.fire()
	assert p.session.played == ['video' + SUBURI + 'de']
	p.event(Events.evVideoSizeChanged)
	p.event(Events.evVideoSizeChanged)
	assert p.session.seeks == [60 * SECOND]
	p.audioSelection()
	assert p.session.dialog[1]['selection'] == 1


def test_failing_audio_track(player):
	""" Back to the old one, at the old position """
	p = player('video' + SUBURI + 'en', audio_tracks=TRACKS)
	p.event(Events.evVideoSizeChanged)
	p.session.position = [0, 60 * SECOND]
	p.audioSelected(TRACKS[1])
	p.restartTimer.fire()
	p.event(ERROR)
	p.restartTimer.fire()
	assert p.session.played == ['video' + SUBURI + 'de', 'video' + SUBURI + 'en']
	p.event(Events.evVideoSizeChanged)
	assert p.session.seeks == [60 * SECOND]


def test_audio_track_not_changed(player):
	p = player('video' + SUBURI + 'en', audio_tracks=TRACKS)
	p.audioSelected(None)
	p.audioSelected(TRACKS[0])
	assert not p.restartTimer.active
	p.audioSelected(('Open Audio options', None))
	assert p.receiver_audio == 1


def test_audio_track_after_the_fallback(player):
	""" The choice was open while a lower quality without DASH started """
	p = player('video', audio_tracks=TRACKS)
	p.audioSelected(TRACKS[1])
	assert not p.restartTimer.active


@pytest.mark.parametrize('position,length,ended,expected', (
	(300, 600, False, [300]),
	(300, 600, True, [300]),  # the connection broke
	(590, 600, False, []),
	(600, 600, True, []),
	(0, 600, True, []),  # some players are at 0 after the end
	(300, 0, False, [300]),
	(300, 0, True, []),  # length not known: most likely the end
	(5, 600, False, [60]),  # stopped before the old position was used
))
def test_save_position(player, position, length, ended, expected):
	saved = []
	p = player('1080', saved=saved)
	p.seekPosition = 60 * SECOND
	p.session.position = [0, position * SECOND]
	p.session.length = [0, length * SECOND]
	p.savePosition('quit', ended)
	assert saved[1:] == [seconds * SECOND for seconds in expected]


@pytest.mark.parametrize('gst,seeks', ((0, []), (10041, [20 * SECOND])))
def test_skip_segment(player, gst, seeks):
	""" Only with a player which can seek in DASH """
	p = player('video' + SUBURI + 'en', gst=gst)
	p.session.position = [0, 10 * SECOND]
	p.skip_segments = [(5, 20)]
	p.skipTimerCheck()
	assert p.session.seeks == seeks


@pytest.mark.parametrize('url,tracks', (('video', TRACKS), ('video' + SUBURI + 'en', [])))
def test_audio_of_the_receiver(player, url, tracks):
	p = player(url, audio_tracks=tracks)
	p.audioSelection()
	assert p.receiver_audio == 1
	assert p.session.dialog is None


@pytest.mark.parametrize('version,tracks', ((0, False), (10040, False), (10041, True)))
def test_audio_track_gstplayer(player, version, tracks):
	""" Only a gstplayer2 which can seek in DASH """
	p = player('video' + SUBURI + 'en', gst=version, audio_tracks=TRACKS)
	p.audioSelection()
	assert (p.session.dialog is not None) == tracks
	assert p.receiver_audio == (0 if tracks else 1)
