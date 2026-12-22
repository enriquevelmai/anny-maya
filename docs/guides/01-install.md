# 1. Install

Guides: **1 Install** · [2 Your first body](02-your-first-body.md) ·
[3 Face and GNM head](03-face-and-gnm-head.md) ·
[4 Pose, rig and export](04-pose-rig-and-export.md) ·
[5 Updating and troubleshooting](05-updating-and-troubleshooting.md) ·
[6 Scripting](06-scripting.md)

## Before you start

- Autodesk Maya 2022–2027 on Windows, Linux or macOS.
- An internet connection for the first run.
- Windows: nothing else. The module downloads its own portable Python.
- Linux: `python3` with `venv` (`sudo apt install python3-venv`).
- macOS: `python3`. Maya's own `mayapy` is used if none is found.

The module never installs anything outside its own folder.

## Install by drag and drop

1. On the repo page, click **Code ▸ Download ZIP**. Extract it anywhere.
2. Start Maya.
3. Drag `drag_and_drop_install.py` from your file browser into a Maya
   viewport. Keep the file next to the `anny-maya` folder when you drag it.
4. The **Anny first-run setup** dialog lists what it needs. Click
   **Download**.
5. Wait for "Setup complete - Anny is ready." and click **OK**.
6. The **Anny installed** dialog shows where the module went. Click **OK**.
7. Open **Anny ▸ Anny Body Panel...** (or click the new **Anny** shelf
   button).

If an install already exists, step 3 asks to **Replace** its code and docs.
The downloaded runtime and Anny data there are kept.

## What the first-run setup downloads

| Piece | Size | Where it goes |
|---|---|---|
| Portable Python 3.12 + numpy (Windows) | ~30 MB | `runtime/` |
| Python venv from your `python3` + numpy (Linux/macOS) | numpy only | `runtime/` |
| NAVER Anny v0.6.1 assets (CC0 / Apache-2.0) | ~48 MB | `external/anny_data/` |
| One-time model compilation (~20 s) | no download | `external/anny_data/` |

Anny's assets come from one exact, pinned commit of `naver/anny`
(`external/ANNY_DATA.json`). Only the needed asset folders are extracted.
There is no PyTorch and nothing under a non-commercial licence.

Later, optional features ask before they download anything:

| Feature | Size | Asked when |
|---|---|---|
| GNM head (Google GNM v4, Hugging Face) | ~87 MB | You tick **Use GNM head** |
| **From Photo…** (Google's face tracker + packages) | ~310 MB | First photo |
| **Track tongue** (Google's large face model) | 1.9 GB | First photo with it ticked |

Each file is pinned to an exact revision and checksum.

## Manual install

1. Copy `ANNY.mod` and the `anny-maya/` folder into
   `~/Documents/maya/modules/`.
2. Restart Maya.
3. Open **Anny ▸ Anny Body Panel...**. It offers the same first-run setup.

## What you get

- The module copied to `~/Documents/maya/modules/anny-maya`, registered by
  `ANNY.mod`. It loads on every Maya launch.
- An **Anny** menu in Maya's main menu bar and an **Anny** shelf button.
- You can delete the zip and the extracted folder. Everything now runs
  offline.

The **Anny** menu:

| Item | What it does |
|---|---|
| **Anny Body Panel...** | Opens the panel |
| **Quick: Random Body** | Creates a new body with random phenotypes |
| **Quick: Average Body** | Creates a new body at the average |
| **Bake Selected Body to Rig** | Joints + skinCluster + blendShapes from the selected body |
| **Export Selected Rig (FBX)...** | Exports the selected baked rig |
| **Add Shelf Button** | Adds an Anny button to the current shelf |
| **Check for Updates...** | Checks GitHub for a newer anny-maya |
| **Run GUI Test** | Runs the in-Maya panel test (cleans up after itself) |
| **Licenses...** | Shows every licence involved |

Folder layout:

```
drag_and_drop_install.py   <- drag into Maya to install
ANNY.mod                   <- module descriptor (manual install)
anny-maya/                 <- the Maya module
  scripts/userSetup.py     <- adds the "Anny" menu on launch
  scripts/anny_maya/       <- Maya-side package (pure python, no numpy)
  external/                <- numpy port + worker (run in runtime/)
    anny_data/             <- NAVER Anny assets (downloaded on first run)
    gnm_data/              <- Google GNM v4 head (optional, downloaded on use)
    gnm_repo/              <- Google's GNM code (optional, for From Photo)
  runtime/                 <- module's own Python (set up on first run)
  tests/                   <- validation vs official Anny, GUI smoke test
  build_module.py          <- dev: first-run setup without Maya
```

## If something goes wrong

- **"Could not find the anny-maya module next to this installer."** You
  dragged the installer alone. Keep it in the extracted repo, beside the
  `anny-maya` folder.
- **"Installed, but live-load failed … Restart Maya to finish loading."**
  Restart Maya. The menu appears on launch.
- **Setup failed on Linux with a venv error.** Install your distro's
  `python3-venv` package, then open **Anny ▸ Anny Body Panel...** again.
- **You clicked Cancel in the setup.** Nothing is lost. Opening the panel
  offers the setup again.
- **No Anny menu after a manual install.** Check that `ANNY.mod` and the
  `anny-maya` folder are both directly inside `~/Documents/maya/modules/`,
  then restart Maya.

More in [Updating and troubleshooting](05-updating-and-troubleshooting.md).

Next: [Your first body](02-your-first-body.md).
