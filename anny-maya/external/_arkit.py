# Copyright 2026 Enrique Velasco Mairal
# The blendshapes themselves are Google GNM's (https://github.com/google/GNM,
# https://huggingface.co/google/gnm-v4), Copyright 2026 Google LLC, licensed
# under the Apache License, Version 2.0; this file only regroups them.
# "ARKit" is a trademark of Apple Inc.; only the blendshape names are used.
# SPDX-License-Identifier: Apache-2.0
"""The 52 ARKit facial actions on the Google GNM head (numpy only).

GNM v4 ships, next to the head, the same head with 68 named face blendshapes
(``gnm_openxr_head.npz``, the OpenXR face-tracking set): artist-made, one per
facial action, already split left/right. They share the head's mesh and
template, so their deltas add directly to its bind pose.

ARKit's 52 are the same facial actions with a coarser split, so each ARKit
shape is the sum of the OpenXR shapes it covers (mouthFunnel = the four lip
funnelers, eyeBlinkLeft = eyes_closed_l, ...). Two adjustments:

  * eyeLook*: GNM's eyes_look_* only move the eyelids (its eyeballs turn with
    joints), while an ARKit eyeLook is expected to turn the eye, so the
    eyeball is also rotated about GNM's eye joint;
  * eyeBlink*: the lid also comes forward a little, so the cornea does not
    show through it on faces other than the average one (BLINK_FORWARD).

Earlier versions derived these shapes from GNM's 20 sampled expressions with
painted masks; the real blendshapes replace all of that.

All deltas live in GNM's frame (metres, Y up, +Z front, +X = the subject's
left, like Anny) and are gathered once into ``arkit_compiled_vN.npz``; at
evaluation they are a weighted sum added to GNM's bind pose (identity
independent - GNM's expression term is additive), so slider = bake.
"""

from __future__ import annotations

import os

import numpy as np

ARKIT_COMPILED_VERSION = 3  # 3: GNM v4's own blendshapes (was: derived)
ARKIT_COMPILED_NAME = "arkit_compiled_v%d.npz" % ARKIT_COMPILED_VERSION
OPENXR_REL = os.path.join("v4_0", "gnm_openxr_head.npz")

# Eye looks: eyeball rotation (degrees) at weight 1.
LOOK_DEG = {"Up": 15.0, "Down": 20.0, "In": 22.0, "Out": 22.0}
# GNM's eyes_closed is modelled on the average head. On other faces the
# cornea can show through the closed lid, so the lid also comes forward by
# this much (metres) where it moves most. Measured with visible_eyeball() on
# 40 random heads: eyeball still showing 2-5% of its open area without it,
# under 0.5% with it (the shapes derived in earlier versions: 0.1-1.2%).
BLINK_FORWARD = 0.003


def _recipes():
  """ARKit name -> the OpenXR shapes that add up to it. Left/right are the
  subject's own in both sets."""
  one = {
      "jawOpen": "jaw_drop", "jawForward": "jaw_thrust",
      "jawLeft": "jaw_sideways_left", "jawRight": "jaw_sideways_right",
      "mouthClose": "lips_toward", "mouthLeft": "mouth_left",
      "mouthRight": "mouth_right", "mouthShrugLower": "chin_raiser_b",
      "mouthShrugUpper": "chin_raiser_t", "tongueOut": "tongue_out",
  }
  both = {
      "browInnerUp": "inner_brow_raiser", "cheekPuff": "cheek_puff",
      "mouthPucker": "lip_pucker",
  }
  sided = {
      "eyeBlink": "eyes_closed", "eyeSquint": "lid_tightener",
      "eyeWide": "upper_lid_raiser", "eyeLookUp": "eyes_look_up",
      "eyeLookDown": "eyes_look_down", "browDown": "brow_lowerer",
      "browOuterUp": "outer_brow_raiser", "cheekSquint": "cheek_raiser",
      "noseSneer": "nose_wrinkler", "mouthSmile": "lip_corner_puller",
      "mouthFrown": "lip_corner_depressor", "mouthDimple": "dimpler",
      "mouthStretch": "lip_stretcher", "mouthPress": "lip_pressor",
      "mouthLowerDown": "lower_lip_depressor",
      "mouthUpperUp": "upper_lip_raiser",
  }
  out = {k: [v] for k, v in one.items()}
  out.update({k: [v + "_l", v + "_r"] for k, v in both.items()})
  for k, v in sided.items():
    out[k + "Left"], out[k + "Right"] = [v + "_l"], [v + "_r"]
  out["mouthFunnel"] = ["lip_funneler_" + c for c in ("lb", "lt", "rb", "rt")]
  out["mouthRollLower"] = ["lip_suck_lb", "lip_suck_rb"]
  out["mouthRollUpper"] = ["lip_suck_lt", "lip_suck_rt"]
  # In = towards the nose: the left eye then looks to the subject's right.
  out["eyeLookInLeft"], out["eyeLookOutLeft"] = (
      ["eyes_look_right_l"], ["eyes_look_left_l"])
  out["eyeLookInRight"], out["eyeLookOutRight"] = (
      ["eyes_look_left_r"], ["eyes_look_right_r"])
  return out


RECIPES = _recipes()


def _rot(axis, deg):
  a = np.asarray(axis, np.float64)
  a = a / np.linalg.norm(a)
  t = np.deg2rad(deg)
  k = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
  return np.eye(3) + np.sin(t) * k + (1 - np.cos(t)) * k @ k


def load_openxr(path):
  """{name: (V, 3) float64 delta} of GNM's OpenXR blendshapes."""
  with np.load(path, allow_pickle=False) as z:
    return dict(zip([str(n) for n in z["expression_names"]],
                    z["expression_basis"].astype(np.float64)))


# --- compile -----------------------------------------------------------------------

def compile_arkit(gnm, openxr_path, labels):
  """(N, V, 3) float32 deltas in GNM's frame, one per ARKit ``labels``."""
  xr = load_openxr(openxr_path)
  T = gnm.template
  if next(iter(xr.values())).shape != T.shape:
    raise RuntimeError("GNM's blendshape file does not match the head.")

  def look(side, direction):
    out_sign = 1.0 if side == "Left" else -1.0   # 'out' = towards the ear
    axis, deg = {
        "Up": ([-1.0, 0.0, 0.0], LOOK_DEG["Up"]),
        "Down": ([1.0, 0.0, 0.0], LOOK_DEG["Down"]),
        "Out": ([0.0, out_sign, 0.0], LOOK_DEG["Out"]),
        "In": ([0.0, -out_sign, 0.0], LOOK_DEG["In"]),
    }[direction]
    part = side.lower() + "_eye"
    d = np.zeros_like(T)
    sel = gnm.group(part) > 0.5
    p = T[sel] - gnm.joint_template[gnm.joint_names.index(part)]
    d[sel] = p @ _rot(axis, deg).T - p
    return d

  missing = [l for l in labels if l not in RECIPES]
  if missing:
    raise RuntimeError("no GNM recipe for %s" % ", ".join(missing))
  out = {}
  for l in labels:
    d = sum(xr[src] for src in RECIPES[l])
    if l.startswith("eyeLook"):
      side = "Left" if l.endswith("Left") else "Right"
      d = d + look(side, l[len("eyeLook"):-len(side)])
    elif l.startswith("eyeBlink"):
      move = np.linalg.norm(d, axis=1)
      d = d + np.outer(move / move.max(), [0.0, 0.0, BLINK_FORWARD])
    out[l] = d
  return np.stack([out[l] for l in labels]).astype(np.float32)


def visible_eyeball(gnm, verts, side, res=0.00025):
  """Front-view pixels (res metres) where the eyeball is the nearest
  surface (how BLINK_FORWARD was measured), inside a box around that eye - an orthographic z-buffer over
  the quads near the eye."""
  ej = gnm.joint_template[gnm.joint_names.index(
      "left_eye" if side == "Left" else "right_eye")]
  ball = gnm.group("left_eye" if side == "Left" else "right_eye") > 0.5
  lo = ej[:2] - np.array([0.025, 0.02])
  hi = ej[:2] + np.array([0.025, 0.02])
  q = gnm.quads
  c = verts[q][:, :, :2].mean(axis=1)
  near = np.all((c > lo) & (c < hi), axis=1) & (verts[q][:, :, 2].mean(1)
                                                > ej[2] - 0.005)
  w, h = (int(np.ceil((hi - lo)[k] / res)) for k in (0, 1))
  zb = np.full((h, w), -np.inf)
  lab = np.zeros((h, w), bool)
  for quad in q[near]:
    is_ball = bool(ball[quad].all())
    for tri in ((quad[0], quad[1], quad[2]), (quad[0], quad[2], quad[3])):
      p = verts[list(tri)]
      xs = (p[:, 0] - lo[0]) / res
      ys = (p[:, 1] - lo[1]) / res
      x0, x1 = max(int(xs.min()), 0), min(int(xs.max()) + 1, w)
      y0, y1 = max(int(ys.min()), 0), min(int(ys.max()) + 1, h)
      if x0 >= x1 or y0 >= y1:
        continue
      d = (xs[1] - xs[0]) * (ys[2] - ys[0]) - (xs[2] - xs[0]) * (ys[1] - ys[0])
      if abs(d) < 1e-12:
        continue
      gx, gy = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
      w1 = ((gx - xs[0]) * (ys[2] - ys[0]) - (xs[2] - xs[0]) * (gy - ys[0])) / d
      w2 = ((xs[1] - xs[0]) * (gy - ys[0]) - (gx - xs[0]) * (ys[1] - ys[0])) / d
      w0 = 1 - w1 - w2
      inside = (w0 >= 0) & (w1 >= 0) & (w2 >= 0)
      z = w0 * p[0, 2] + w1 * p[1, 2] + w2 * p[2, 2]
      reg = zb[y0:y1, x0:x1]
      upd = inside & (z > reg)
      reg[upd] = z[upd]
      lab[y0:y1, x0:x1][upd] = is_ball
  return int(lab.sum())


class ArkitDeltas(object):
  """The compiled per-ARKit GNM deltas; ``delta(weights)`` sums them."""

  def __init__(self, labels, deltas):
    self.labels = list(labels)
    self.index = {l: i for i, l in enumerate(self.labels)}
    self.deltas = deltas

  def delta(self, weights):
    """(V, 3) GNM-frame displacement for {label: weight}, or None."""
    w = [(self.index[k], float(v)) for k, v in (weights or {}).items()
         if v and k in self.index]
    if not w:
      return None
    idx = np.array([i for i, _ in w])
    val = np.array([v for _, v in w])
    return np.einsum("n,nvk->vk", val, self.deltas[idx].astype(np.float64))


def ensure_arkit(gnm_loader, gnm_root, labels, log=None):
  """ArkitDeltas for this install, gathered once and cached next to the GNM
  data. ``gnm_loader`` returns a GNMModel."""
  path = os.path.join(gnm_root, ARKIT_COMPILED_NAME)
  if os.path.isfile(path):
    try:
      with np.load(path, allow_pickle=False) as z:
        if (int(z["version"]) == ARKIT_COMPILED_VERSION
            and [str(x) for x in z["labels"]] == list(labels)):
          return ArkitDeltas(labels, z["deltas"])
    except Exception:
      pass
  if log:
    log("Building the ARKit shapes for the GNM head (one time)...")
  deltas = compile_arkit(gnm_loader(), os.path.join(gnm_root, OPENXR_REL),
                         labels)
  tmp = path + ".tmp.npz"
  np.savez_compressed(tmp, version=ARKIT_COMPILED_VERSION,
                      labels=np.asarray(list(labels)), deltas=deltas)
  os.replace(tmp, path)
  return ArkitDeltas(labels, deltas)


def available(gnm_root):
  return os.path.isfile(os.path.join(gnm_root, OPENXR_REL))
