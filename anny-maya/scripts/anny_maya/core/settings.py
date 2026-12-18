"""User-configurable paths, persisted across Maya sessions via optionVar.

Keys: annyPresetsDir, annyExportsDir. Getters return an existing default
when unset so callers never deal with empty values.
"""

from __future__ import annotations

import logging
import os

from maya import cmds as mc

logger = logging.getLogger(__name__)

_PRESETS_KEY = "annyPresetsDir"
_EXPORTS_KEY = "annyExportsDir"
_PHOTOS_KEY = "annyPhotosDir"
_TONGUE_KEY = "annyTrackTongue"


def _get(key, default):
  if mc.optionVar(exists=key):
    val = mc.optionVar(query=key)
    if val and os.path.isdir(val):
      return val
  return default


def _set(key, value):
  mc.optionVar(stringValue=(key, value))
  logger.info("%s = %s", key, value)


def presets_dir():
  return _get(_PRESETS_KEY, os.path.expanduser("~/Documents/maya/anny_presets"))


def set_presets_dir(path):
  _set(_PRESETS_KEY, path)


def photos_dir():
  """Last folder a photo was picked from (Pictures the first time)."""
  pictures = os.path.join(os.path.expanduser("~"), "Pictures")
  return _get(_PHOTOS_KEY,
              pictures if os.path.isdir(pictures) else os.path.expanduser("~"))


def set_photos_dir(path):
  if os.path.isfile(path):
    path = os.path.dirname(path)
  if os.path.isdir(path):
    _set(_PHOTOS_KEY, path)


def track_tongue():
  return bool(mc.optionVar(exists=_TONGUE_KEY)
              and mc.optionVar(query=_TONGUE_KEY))


def set_track_tongue(on):
  mc.optionVar(intValue=(_TONGUE_KEY, int(bool(on))))


def exports_dir():
  return _get(_EXPORTS_KEY, os.path.expanduser("~/Documents/maya/anny_exports"))


def set_exports_dir(path):
  _set(_EXPORTS_KEY, path)
