# -*- coding: utf-8 -*-
""" The log: targets, masking, size limit """
from __future__ import print_function

import io
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from YouTube import YouTubeLog as ytlog  # noqa: E402


@pytest.fixture
def log_file(monkeypatch, tmpdir):
	path = str(tmpdir.join('youtube.log'))
	monkeypatch.setattr(ytlog, 'log_target', lambda: path)
	monkeypatch.setattr(ytlog, '_last', {'day': None})
	monkeypatch.setattr(ytlog, '_secrets', set())
	return path


def read(path):
	with io.open(path, encoding='utf-8') as f:
		return f.read().splitlines()


def test_file(log_file):
	ytlog.log('[YouTube] Play', 1, None)
	ytlog.log(u'Grüße\nzwei')
	lines = read(log_file)
	assert '===' in lines[0]
	assert [line.split(' ', 1)[1] for line in lines[1:]] == ['[YouTube] Play 1 None', u'Grüße', 'zwei']


@pytest.mark.parametrize('text,expected', (
	('https://x/videoplayback?expire=1&ip=2001%3A9e8&id=5&sig=AB%3D&lsig=C&itag=22',
		'https://x/videoplayback?expire=1&ip=***&id=5&sig=***&lsig=***&itag=22'),
	('https://x/a&suburi=https://x/b?ip=1.2.3.4&itag=140', 'https://x/a&suburi=https://x/b?ip=***&itag=140'),
	('https://m/api/manifest/ip/1.2.3.4/id/5/sig/AB/file.m3u8', 'https://m/api/manifest/ip/***/id/5/sig/***/file.m3u8'),
	('token my-secret-token end', 'token *** end'),
	('[YouTube] Selected: abc, clip=5, tip/1', '[YouTube] Selected: abc, clip=5, tip/1'),
))
def test_mask(log_file, text, expected):
	ytlog.add_secret('my-secret-token')
	ytlog.add_secret('')
	ytlog.log(text)
	assert read(log_file)[-1].split(' ', 1)[1] == expected


def test_size_limit(log_file, monkeypatch):
	monkeypatch.setattr(ytlog, 'MAX_SIZE', 100)
	for number in range(5):
		ytlog.log('x' * 60, number)
	assert read(log_file)[-1].endswith(' 4')
	assert os.path.exists(log_file + '.1')


def test_console_and_off(monkeypatch, capsys):
	monkeypatch.setattr(ytlog, 'log_target', lambda: ytlog.CONSOLE)
	ytlog.log('one', 2)
	monkeypatch.setattr(ytlog, 'log_target', lambda: '')
	ytlog.log('three')
	assert capsys.readouterr()[0] == 'one 2\n'


def test_not_writable(monkeypatch, capsys, tmpdir):
	""" No hard disk: the message goes to the enigma2 log """
	monkeypatch.setattr(ytlog, 'log_target', lambda: str(tmpdir.join('missing', 'youtube.log')))
	ytlog.log('important')
	assert 'important' in capsys.readouterr()[0]
