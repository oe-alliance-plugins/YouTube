""" Log of the plugin. The modules import log as print, so all their messages
go to the target of the setup: the enigma2 log, a file of its own or nothing.
Addresses and keys are masked, users post their log. """
from __future__ import print_function

import io
import os
from datetime import datetime
from re import compile as re_compile
from sys import version_info
from threading import Lock

LOG_FILES = ('/home/root/logs/youtube.log', '/media/hdd/youtube.log', '/tmp/youtube.log')
CONSOLE = 'console'
MAX_SIZE = 2 * 1024 * 1024  # then the file becomes <file>.1

# In an address: the IP of the user and what signs it, as ?ip=...& or /ip/.../
_PRIVATE = re_compile(r'(?i)((?:^|[?&/\s]|%26|%3f)(?:ip|sig|lsig|signature|s|pot|key|access_token|refresh_token|'
	r'device_code|client_secret)(?:=|%3d|/))[^&/\s\'"]+')
_secrets = set()
_lock = Lock()
_last = {'day': None}


def add_secret(value):
	""" A key or token which must not get into the log """
	if value and len(value) > 7:
		_secrets.add(str(value))


def mask(text):
	for secret in list(_secrets):
		text = text.replace(secret, '***')
	return _PRIVATE.sub(r'\1***', text)


def log_target():
	""" A file, CONSOLE or '' (no log) """
	try:
		from Components.config import config
		return config.plugins.YouTube.logTarget.value
	except (ImportError, AttributeError, KeyError):  # setup not loaded yet
		return CONSOLE


def _text(value):
	if version_info[0] == 2 and not isinstance(value, str):
		try:
			return value.encode('utf-8')  # unicode
		except AttributeError:
			pass
	return str(value)


def log(*args):
	""" Same call as print() """
	target = log_target()
	if not target:
		return
	text = mask(' '.join(_text(arg) for arg in args))
	if target == CONSOLE:
		print(text)
		return
	now = datetime.now()
	day = now.strftime('%Y-%m-%d')
	stamp = now.strftime('%H:%M:%S.') + '%03d ' % (now.microsecond // 1000)
	with _lock:  # thumbnails, suggestions and segments come from threads
		lines = ''.join(stamp + line + '\n' for line in text.splitlines() or [''])
		if _last['day'] != day:
			lines = '%s=== %s ===\n' % (stamp, day) + lines
		try:
			if target == LOG_FILES[0] and not os.path.isdir(os.path.dirname(target)):
				os.makedirs(os.path.dirname(target))
			if os.path.exists(target) and os.path.getsize(target) > MAX_SIZE:
				if os.path.exists(target + '.1'):
					os.remove(target + '.1')
				os.rename(target, target + '.1')
			with io.open(target, 'ab') as f:
				f.write(lines if version_info[0] == 2 else lines.encode('utf-8', 'replace'))
			_last['day'] = day
		except (IOError, OSError) as e:  # e.g. no hard disk: do not lose the message
			print('[YouTubeLog] Error writing the log:', e)
			print(text)
