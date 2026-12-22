from re import search
from setuptools import setup
import setup_translate

pkg = 'Extensions.YouTube'
with open('YouTube/__init__.py', encoding='utf-8') as f:
    version = search(r'__version__ = "([^"]+)"', f.read()).group(1)  # The version is only kept there.

setup(name='enigma2-plugin-extensions-youtube',
       version=version,
       author='Taapat',
       author_email='taapat@gmail.com',
       description="Watch YouTube videos",
       package_dir={pkg: 'YouTube'},
       packages=[pkg],
       package_data={pkg: ['*.png', '*.svg', 'icons/*.png', 'icons/*.svg', 'locale/*/LC_MESSAGES/*.mo']},
       cmdclass=setup_translate.cmdclass,  # for translation
      )
