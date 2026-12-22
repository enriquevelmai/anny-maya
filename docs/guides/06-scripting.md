# 6. Scripting

Guides: [1 Install](01-install.md) · [2 Your first body](02-your-first-body.md)
· [3 Face and GNM head](03-face-and-gnm-head.md) ·
[4 Pose, rig and export](04-pose-rig-and-export.md) ·
[5 Updating and troubleshooting](05-updating-and-troubleshooting.md) ·
**6 Scripting**

Everything the panel does goes through one Python object, `AnnyBody`. Run
these in Maya's Script Editor (Python tab). The first-run setup must be
done ([Install](01-install.md)).

## Quick start

```python
import anny_maya
body = anny_maya.create_body(randomize=False)   # live AnnyBody controller
body.set_phenotype("age", 0.9)
body.set_local("nose-scale-vert-incr", 0.5, symmetry=True)
body.set_face("jawOpen", 0.6)
body.set_rotation("upperarm01.L", 2, 45.0, symmetry=True)  # Z, degrees
body.pose_preset("tpose")
state = body.get_state()            # JSON-friendly; body.set_state(state)

from anny_maya.scene import rig
rig.bake_rig(body)                   # joints + skinCluster + 52 blendShapes
```

## Entry points (`anny_maya`)

| Call | What it does |
|---|---|
| `show_ui()` | Opens the Anny Body panel |
| `create_body(seed=None, randomize=True, name="anny_body")` | Builds a body, returns its `AnnyBody` |
| `show_licenses()` | Opens the licences viewer |
| `add_shelf_button(shelf=None)` | Adds the Anny shelf button |
| `check_tool_updates()` | Opens the update dialog |
| `run_gui_test()` | Runs the in-Maya GUI smoke test |
| `reload_package()` | Reloads the package from disk and rebuilds the menu |

`create_body` makes a random body unless `randomize=False`. `seed=None`
gives a different body each call.

## Get a controller for an existing body

```python
from anny_maya.core.body import AnnyBody, find_bodies

names = find_bodies()                    # or find_bodies(selected_only=True)
body = AnnyBody.adopt(names[0])          # restores the saved state
```

`body.transform` is the Maya node. `body.state` is the live state dict.

## Edit one parameter

Every setter updates the mesh at once. Pass `update=False` to stage several
edits, then call `body.refresh()` once.

| Method | Values |
|---|---|
| `set_phenotype(label, value)` | `gender`, `age`, `muscle`, `weight`, `height`, `proportions`, `cupsize`, `firmness`, `african`, `asian`, `caucasian`; 0.5 is neutral, `age` goes down to −1/3 |
| `set_local(label, value, symmetry=False)` | A name from `body.local_labels`, −1…1 |
| `set_face(label, value, symmetry=False)` | A name from `body.face_labels` (ARKit), 0…1 |
| `set_rotation(bone, axis, value, symmetry=False)` | A name from `body.bone_labels`; axis 0/1/2 = X/Y/Z; degrees |
| `rotation(bone)` | Returns `[rx, ry, rz]` |
| `set_translation(axis, value)` | Root position, cm |

`set_local`, `set_face` and `set_rotation` return the list of names they
changed (two with symmetry).

## Bulk operations

| Method | What it does |
|---|---|
| `randomize_phenotypes(seed=None, children=False, extra=False)` | Plausible random body |
| `randomize_local(scale=0.3, seed=None, symmetric=True, labels=None)` | Random local changes within ±scale |
| `randomize_face(scale=0.6, seed=None, symmetric=True, count=6)` | A random expression |
| `apply_pose(rotations, keep_others=False)` | `{bone: [rx, ry, rz]}` in degrees |
| `pose_preset(name)` | `"neutral"`, `"tpose"` or `"arms_down"`; arm bones only |
| `mirror_pose(from_side="L")` | Copies `.L` (or `.R`) rotations to the other side |
| `reset_phenotypes()`, `reset_local(labels=None)`, `reset_face()`, `reset_pose()`, `reset_all()` | Resets |

## Save and restore a look

```python
state = body.get_state()      # a plain dict: json.dumps(state) works
body.set_state(state)
```

The state has `phenotypes`, `local_changes`, `facial_actions`, `rotations`,
`translation` and `head` (`None` for Anny's own head). It is also stored on
the transform in the `annyState` string attribute.

## GNM head

The GNM data must be installed: tick **Use GNM head** once in the panel
([Face and GNM head](03-face-and-gnm-head.md)).

```python
body.set_gnm_head(True)
body.set_gnm("identity", 0, 1.5)          # mode index, standard deviations
body.set_gnm("expression", 100, 1.0, symmetry=True)
body.set_gnm_fit("scale", 1.05)           # also "pitch", ("offset", axis)
body.randomize_gnm("identity", scale=1.0, seed=3)
body.reset_gnm("expression")
body.set_gnm_head(False)                  # back to Anny's own head
```

- `body.has_gnm_head` tells which head is on.
- `body.gnm_identity_groups` and `body.gnm_expression_groups` list the
  regions as `[label, start, end]` index ranges.
- All modes are reachable from script, not only the first ones the panel
  shows.

Import the face of a gnm-maya head:

```python
from anny_maya.core.body import find_gnm_heads

heads = find_gnm_heads()          # gnm-maya heads only; GNM bodies are skipped
if heads:
    body.import_gnm_head(heads[0])
```

`import_gnm_head` returns `True` if that head also had a masked sculpt
layer, which is not transferred.

## Bake and export

```python
from anny_maya.scene import rig, export_fbx

mesh = rig.bake_rig(body, name=None, face=True, apply_pose=True, modes=0)
path = export_fbx.export_rigged_fbx(mesh, path=None)
```

- `face` adds the 52 ARKit targets. With a GNM head it also adds the
  `gnmExpression` target, and `modes` adds the first N GNM expression modes
  of each region.
- `rig.find_rigs(selected_only=False)` lists baked rigs.
- `rig.rig_joints(mesh)` returns the rig's joints in Anny bone order.
  `rig.joint_name("upperarm01.L")` gives the joint name, `upperarm01_L`.
- `export_rigged_fbx` with `path=None` writes next to the current scene, or
  to `~/Documents/maya/anny_exports/` for an unsaved scene. It returns the
  path written.

## What you get

- The same bodies and rigs as the panel, reproducible from a script.
- States you can store as JSON and apply to any body.

## If something goes wrong

- **`ValueError: unknown phenotype`** — use one of the eleven names above.
- **A local change or face name has no effect after `set_state`.** Unknown
  names are dropped. Check `body.local_labels` and `body.face_labels`.
- **`RuntimeError: The GNM head data is not installed`** — tick
  **Use GNM head** in the panel once to download it.
- **"Anny data not downloaded yet"** — open the panel once to run the
  first-run setup.

Headless testing (mayapy):

```
mayapy -c "import sys; sys.path.insert(0, r'<repo>/anny-maya/scripts'); from anny_maya import smoke_test; smoke_test.run_headless()"
```

Back to the [README](../../README.md).
