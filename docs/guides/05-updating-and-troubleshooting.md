# 5. Updating and troubleshooting

Guides: [1 Install](01-install.md) · [2 Your first body](02-your-first-body.md)
· [3 Face and GNM head](03-face-and-gnm-head.md) ·
[4 Pose, rig and export](04-pose-rig-and-export.md) ·
**5 Updating and troubleshooting** · [6 Scripting](06-scripting.md)

## Update anny-maya

1. Choose **Anny ▸ Check for Updates...**.
2. If a newer version exists, the dialog shows the installed and the latest
   version. Click **Download**.
3. When "anny-maya updated" appears, click **Continue**.
4. Close and re-open the Anny panel. Restarting Maya is optional
   (**Restart Maya** does it for you).

The panel also checks quietly each time it opens and offers **Download** or
**Skip**. Offline, it stays silent.

### Choose a channel

1. In the update dialog, click **Change Channel...**.
2. Pick one:
   - **Releases (stable)** — published versions only. The default.
   - **Dev (latest commits)** — the tip of `main`, before a release.

### What an update touches

| Replaced | Never touched |
|---|---|
| `scripts/`, `tests/` | `runtime/` (the module's Python) |
| Loose `.py` / `.json` files in `external/` | `external/anny_data/` |
| Top-level files (README, NOTICE, LICENSE) | `external/gnm_data/`, `external/gnm_repo/` |

The download is always an exact tag or commit, never a branch zip. If the
new version pins a newer Anny commit, the Anny data is downloaded again the
next time the panel opens. Your scenes are not affected: each body keeps its
state in `annyState`.

## What you get

- The new code loaded in the running Maya, without a restart.
- The same runtime and downloaded data as before.

## If something goes wrong

### Updating

- **"Could not check for updates"** — no connection to GitHub. Try later.
- **"Module folder is not writable"** — the install folder is read-only for
  your user. Fix its permissions, or install your own copy with the
  [drag-and-drop installer](01-install.md).
- **"Files updated but the version could not be recorded"** — make
  `TOOL_VERSION.json` in the module folder writable and update again.
- **The panel still looks like the old version.** Close and re-open it. If
  it persists, restart Maya.

### Setup and runtime

- **The first-run setup failed.** Read the reason in the dialog, fix it
  (usually the connection) and open **Anny ▸ Anny Body Panel...** again. It
  re-offers whatever is still missing.
- **Linux: "Could not create the module's Python environment".** Install
  your distro's `python3-venv` package and retry.
- **Linux/macOS: you moved the module folder and nothing starts.** The
  venv in `runtime/` remembers where it was built. Delete `runtime/` and
  open the panel; it is rebuilt.
- **"Anny's bundled Python not found"** or **"Anny data not downloaded
  yet"** — open the Anny panel to run the first-run setup again.
- **"Anny server failed to start" / "Anny server died".** The model
  process stopped. The message includes its log. Close and re-open the
  panel; if it repeats, report it with that text.

### In the panel

- **Any error dialog.** It names what failed and why. The full traceback is
  in Maya's Script Editor; anny-maya lines start with `[Anny]`.
- **The Anny menu is missing.** Restart Maya. If it is still missing, check
  that `ANNY.mod` is in `~/Documents/maya/modules/` next to the `anny-maya`
  folder.
- **The Face tab is greyed out.** See
  [Face and GNM head](03-face-and-gnm-head.md#if-something-goes-wrong).
- **Export or rig tools ask for a baked rig.** See
  [Pose, rig and export](04-pose-rig-and-export.md#if-something-goes-wrong).

### Check your install

Choose **Anny ▸ Run GUI Test**. It opens the panel, exercises it and cleans
up after itself.

### Report a bug

Open an issue on the
[repository](https://github.com/enriquevelmai/anny-maya/issues) with:

- your OS and Maya version,
- the anny-maya version (**Anny ▸ Check for Updates...** shows it),
- the full text of the error dialog or the Script Editor.

Next: [Scripting](06-scripting.md).
