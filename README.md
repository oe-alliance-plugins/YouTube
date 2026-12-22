# <p align="center">YouTube Plugin for Enigma2 (E²)</p>

<p align="center">
  <a href="https://github.com/oe-alliance-plugins/YouTube"><img alt="Repository size" src="https://img.shields.io/github/repo-size/oe-alliance-plugins/YouTube.svg"></a>
  <a href="https://visitorbadge.io/status?path=https://github.com/oe-alliance-plugins/YouTube"><img alt="Views" src="https://api.visitorbadge.io/api/visitors?path=https://github.com/oe-alliance-plugins/YouTube&label=Views&countColor=blue&style=flat"></a>
  <a href="https://visitorbadge.io/status?path=https://github.com/oe-alliance-plugins/YouTube"><img alt="Visitors today" src="https://api.visitorbadge.io/api/daily?path=https://github.com/oe-alliance-plugins/YouTube&label=Visitors%20Today&countColor=blue&style=flat"></a>
</p>

---

### 📦 Overview

Search and watch YouTube videos and manage your YouTube account - all on your Enigma2 receiver.

**Key features**
- Search videos, channels, playlists and live broadcasts, with search history,
  region, language, order and safe search settings
- Your account: subscriptions, playlists, liked videos, rating, subscribing
  (sign in with a code on another device)
- Favorite channels without an account
- Channel lists filtered on videos, Shorts or both
- Playback up to 2160p with DASH (video and audio as two streams), live HLS
  by the resolution and frame rate the receiver supports
- The next lower quality when a video does not start
- Audio track of the original language or of the search language, never the
  "stable volume" (DRC) copy when a normal one exists
- Other languages of a video with the AUDIO key during playback (DASH with
  exteplayer3 or gstplayer2), at the same position
- Media player chosen automatically (exteplayer3 or gstplayer2 through
  ServiceApp for DASH, else the image's player), or set by hand
- Resume from the last position, play next / previous, repeat
- Skip sponsor segments marked by the [SponsorBlock](https://sponsor.ajay.app)
  community (off by default; only the first characters of a hash of the
  video id are sent)
- Live streams into the bouquet "YouTube" through streamlinksrv
- Download videos, merged with FFmpeg into MKV, MP4 or TS
- Log for error reports: into the enigma2 log or a file of its own, keys and
  the IP address are masked

Package: `enigma2-plugin-extensions-youtube`

### 🔑 Own API key

The plugin comes with an API key and OAuth client of its own. To use yours, put them into
`/etc/enigma2/YouTube.key` (template: [YouTube.key](src/etc/YouTube.key)) and restart the GUI.

---

<div align="center">
<table>
  <tr>
    <td><b>🏗️ Build</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/buildbot.yml"><img alt="Build" src="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/buildbot.yml/badge.svg"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/compile.yml"><img alt="Compile" src="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/compile.yml/badge.svg"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/tests.yml/badge.svg"></a>
      <br>
      <a href="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/pylint.yml"><img alt="Lint" src="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/pylint.yml/badge.svg"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/ruff.yml"><img alt="Ruff" src="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/ruff.yml/badge.svg"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/autotag.yml"><img alt="Autotag" src="https://github.com/oe-alliance-plugins/YouTube/actions/workflows/autotag.yml/badge.svg"></a>
    </td>
  </tr>
  <tr>
    <td><b>🔍 Code quality</b></td>
    <td>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Quality Gate" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=alert_status"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Reliability" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=reliability_rating"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Security" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=security_rating"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Maintainability" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=sqale_rating"></a>
      <br>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Bugs" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=bugs"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Vulnerabilities" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=vulnerabilities"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Code smells" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=code_smells"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Duplicated lines" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=duplicated_lines_density"></a>
      <a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="Lines of code" src="https://sonarcloud.io/api/project_badges/measure?project=oe-alliance-plugins_YouTube&metric=ncloc"></a>
    </td>
  </tr>
  <tr>
    <td><b>📦 Releases</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YouTube/tags"><img alt="Latest version" src="https://img.shields.io/github/v/tag/oe-alliance-plugins/YouTube?label=Latest%20version&color=darkviolet"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/releases/latest"><img alt="Release date" src="https://img.shields.io/github/release-date/oe-alliance-plugins/YouTube?label=From&color=darkviolet"></a>
    </td>
  </tr>
  <tr>
    <td><b>📈 Activity</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YouTube/commits"><img alt="Last commit" src="https://img.shields.io/github/last-commit/oe-alliance-plugins/YouTube"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/commits"><img alt="Commits per year" src="https://img.shields.io/github/commit-activity/y/oe-alliance-plugins/YouTube.svg?label=commits%2Fyear"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/commits"><img alt="Commits per month" src="https://img.shields.io/github/commit-activity/m/oe-alliance-plugins/YouTube.svg?label=commits%2Fmonth"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/graphs/contributors"><img alt="Contributors" src="https://img.shields.io/github/contributors/oe-alliance-plugins/YouTube?style=flat"></a>
    </td>
  </tr>
  <tr>
    <td><b>🤝 Community</b></td>
    <td>
      <a href="https://github.com/oe-alliance-plugins/YouTube/stargazers"><img alt="Stars" src="https://img.shields.io/github/stars/oe-alliance-plugins/YouTube?style=flat"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/forks"><img alt="Forks" src="https://img.shields.io/github/forks/oe-alliance-plugins/YouTube?style=flat"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/issues"><img alt="Issues" src="https://img.shields.io/github/issues/oe-alliance-plugins/YouTube?color=blue&style=flat"></a>
      <a href="https://github.com/oe-alliance-plugins/YouTube/pulls"><img alt="Pull requests welcome" src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat"></a>
    </td>
  </tr>
  <tr>
    <td><b>🧾 Project</b></td>
    <td>
      <a href="LICENSE.txt"><img alt="License GPLv2" src="https://img.shields.io/badge/License-GPLv2-blue.svg"></a>
      <img alt="Platform Enigma2" src="https://img.shields.io/badge/Platform-Enigma2-orange.svg">
      <a href="https://python.org"><img alt="Python 2.7 and 3" src="https://img.shields.io/badge/Python-2.7%20%7C%203.x-darkviolet.svg?style=flat"></a>
    </td>
  </tr>
</table>
<a href="https://sonarcloud.io/summary/new_code?id=oe-alliance-plugins_YouTube"><img alt="SonarQube Cloud" src="https://sonarcloud.io/images/project_badges/sonarcloud-light.svg"></a>
</div>

---

### 📜 License Information [![License: GPL v2](https://img.shields.io/badge/License-GPLv2-blue.svg)](https://www.gnu.org/licenses/old-licenses/gpl-2.0)

This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation

This plugin is released under GPLv2. See [LICENSE](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) for full details.

---

### 🙏 Credits

**🧑‍💻 Author**
- Original idea and created by **[Taapat](https://github.com/Taapat/enigma2-plugin-youtube)**

**Special thanks**
- All contributors and testers
- Open source community
- Enigma2 developers

---

### 🤝 Contributing & Contact

The YouTube plugin is created by users for users and we welcome every contribution. There are no highly paid developers. There are only users who have seen a problem and done their best to fix it. This means it will always need the contributions of users like you. How can you get involved?

For questions or feedback, feel free and please open an issue or contribute with a Pull Request!

Pull requests are very welcome for:
- **Coding:** Developers can help by fixing a bug, adding new features, Integration improvements, Feature enhancements
- **Localization:** Translate into your native language.
- **Helping users:** Our support process relies on enthusiastic contributors like you to help others.

Your contribution is very welcome! Follow these steps:

1. 🍴 Fork this repository
2. 🔄 Create a branch for your feature
3. 💻 Make your changes
4. ✅ Commit using conventional messages
5. 📤 Push to your branch
6. 🔍 Open a Pull Request

Enjoy and help us improve it today. :)

### 🚨 Disclaimer

The project author is not responsible for how this software is used by others. It is not intended to be used for accessing or distributing copyrighted materials without authorization.
Users are solely responsible for determining the legality of their actions.

This repository has no control over the streams, links, or the legality of the content provided by the different hosts (including all mirror sites). It is the end user's responsibility to ensure the legal use of these streams, and we strongly recommend verifying that the content complies with all applicable laws, including copyright laws and regulations of your country's jurisdiction before use.

---

### 🛠️ Tests

[tests.yml](.github/workflows/tests.yml) runs pytest on Python 3 and 2.7: offline tests of the format, audio and
HLS choice, and live tests against YouTube (also weekly). The code has to run on both, Python 2.7 for older images.
Offline tests locally (the script changes `src/YouTube`: run it in a copy):

```sh
sh .github/scripts/prepare-tests.sh
pytest test/test_offline.py
```

---

### 🤝 Contributing Details

For detailed contributing guidelines including testing procedures and AI policy, please see [CONTRIBUTING.md](https://github.com/oe-alliance-plugins/.github/blob/main/docs/CONTRIBUTING.md).

---

### 🔒 Privacy policy

[Plugin privacy policy](http://taapat.ho.ua/license.html)

### 🖼️ Screenshots

![](https://user-images.githubusercontent.com/1623947/79112992-8f371f00-7d88-11ea-8858-480c5fe94faa.jpg)

![](https://user-images.githubusercontent.com/1623947/79112997-91997900-7d88-11ea-903e-1502e1dbbd9c.jpg)

![](https://user-images.githubusercontent.com/1623947/79113003-978f5a00-7d88-11ea-8b18-60b04ec0e3c7.jpg)

![](https://user-images.githubusercontent.com/1623947/79113010-99f1b400-7d88-11ea-985f-c9a45628b4b6.jpg)

![](https://user-images.githubusercontent.com/1623947/79113014-9c540e00-7d88-11ea-9281-e5788dac44ba.jpg)

---

⭐️ If you find this plugin useful, please give it a star on GitHub!
Thanks! ❤️ 💞 💖 ❤️‍🔥 💗
