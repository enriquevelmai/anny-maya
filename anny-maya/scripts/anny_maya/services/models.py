"""Google's GNM v4 model files for the GNM head: where they live, fetching them.

Since v4 the google/GNM repo holds only code; the weights are published on
Hugging Face (Apache-2.0, no account needed). They go inside the module, to
``external/gnm_data/``, like everything else this tool downloads.

Each file is pinned in ``external/GNM_DATA.json`` to an exact revision and
SHA-256, so every install runs the weights this version was tested with.
Downloads resume after a dropped connection (Hugging Face's CDN does stall now
and then on big files).
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
import time
import urllib.request

from anny_maya.core import config

logger = logging.getLogger(__name__)

WEIGHTS_DIR = config.GNM_ROOT

# "head": the head itself and the same head with 68 named face blendshapes
# (the source of its ARKit shapes). "prediction": photo fitting only - the
# face landmark detector and the expression -> blendshape-weights model.
# "tongue" (optional): Google's mesh regressor; the fit starts from its guess
# of the whole face, which is what finds a tongue that is sticking out.
_LABEL = {"head": "GNM head model", "prediction": "face tracking models",
          "tongue": "tongue tracking model"}


def _pin():
  with open(config.GNM_PIN_FILE) as f:
    return json.load(f)


def files(group):
  """[(local path, url, bytes, sha256)] of one group."""
  pin = _pin()
  return [(name, pin["weights_host"] + rel, size, sha)
          for name, rel, size, sha in pin["weights"][group]]


def path(name):
  return os.path.join(WEIGHTS_DIR, *name.split("/"))


def available(group):
  """Files are verified when downloaded, so the size is enough here."""
  return all(os.path.isfile(path(n)) and os.path.getsize(path(n)) == size
             for n, _url, size, _sha in files(group))


def megabytes(group):
  return round(sum(f[2] for f in files(group)) / 1e6)


def _sha256(p):
  h = hashlib.sha256()
  with open(p, "rb") as f:
    for block in iter(lambda: f.read(1 << 20), b""):
      h.update(block)
  return h.hexdigest()


_RETRIES = 8
_STALL_SECONDS = 20  # no data for this long = dropped; reconnect and resume


def _fetch(url, dest, size, sha, progress):
  """Download ``url`` to ``dest``: resumes, retries, verifies, then renames."""
  os.makedirs(os.path.dirname(dest), exist_ok=True)
  part = dest + ".part"
  error = None
  for attempt in range(_RETRIES):
    have = os.path.getsize(part) if os.path.isfile(part) else 0
    if have > size:
      os.remove(part)
      have = 0
    if have < size:
      req = urllib.request.Request(url, headers={"User-Agent": "anny-maya"})
      if have:
        req.add_header("Range", "bytes=%d-" % have)
      try:
        with urllib.request.urlopen(req, timeout=_STALL_SECONDS) as r:
          if have and r.status != 206:  # server ignored the range
            have = 0
          with open(part, "ab" if have else "wb") as f:
            while True:
              block = r.read(1 << 18)
              if not block:
                break
              f.write(block)
              have += len(block)
              progress(have)
      except OSError as e:  # URLError, timeouts and resets are all OSError
        error = e
        logger.warning("Download interrupted (%s); resuming…", e)
        time.sleep(min(2 ** attempt, 10))
        continue
    if os.path.getsize(part) != size:
      error = RuntimeError("the connection closed early")
      continue
    if _sha256(part) != sha:
      os.remove(part)
      error = RuntimeError("the file arrived damaged (checksum mismatch)")
      continue
    os.replace(part, dest)
    return
  raise RuntimeError("Could not download %s from huggingface.co:\n%s"
                     % (os.path.basename(dest), error))


def ensure(group, status=lambda msg, **kw: None):
  """Download whatever is missing in ``group``. ``status(msg, tick=False)``
  refreshes the text without advancing the bar. Returns True if it did."""
  if available(group):
    return False
  total, label = megabytes(group), _LABEL[group]
  status("Downloading the %s (%d MB)…" % (label, total))
  done = 0
  for name, url, size, sha in files(group):
    dest = path(name)
    if not (os.path.isfile(dest) and os.path.getsize(dest) == size):
      shown = {"mb": -1}

      def progress(have, base=done, shown=shown):
        mb = int((base + have) / 1e6)
        if mb != shown["mb"]:
          shown["mb"] = mb
          status("Downloading the %s (%d / %d MB)…" % (label, mb, total),
                 tick=False)

      _fetch(url, dest, size, sha, progress)
    done += size
  logger.info("%s ready in %s", label, WEIGHTS_DIR)
  return True
