# 3. Face and GNM head

Guides: [1 Install](01-install.md) · [2 Your first body](02-your-first-body.md)
· **3 Face and GNM head** ·
[4 Pose, rig and export](04-pose-rig-and-export.md) ·
[5 Updating and troubleshooting](05-updating-and-troubleshooting.md) ·
[6 Scripting](06-scripting.md)

The **Face** tab makes expressions with the 52 ARKit facial actions. The
**Head** tab swaps Anny's head for a Google GNM head. The two work together:
the Face tab drives whichever head is on.

![ARKit facial actions on a GNM head](../preview_arkit.png)

## Make an expression (Face tab)

<img src="../img/panel_face.png" alt="Face tab" width="320">

1. Open the **Face** tab.
2. For a quick start, pick a preset in the drop-down (**Anger**, **Blink**,
   **Open mouth**, **Sadness**, **Smile**, **Surprise**) and click
   **Apply**. It replaces the current face.
3. Expand a group — **Brows**, **Eyes**, **Cheeks & Nose**, **Jaw**,
   **Mouth**, **Tongue** — and drag the sliders. Each one is an ARKit
   action (`eyeBlinkLeft`, `jawOpen`, `mouthSmileLeft`…) from 0 to 1.
4. With **Symmetry** ticked, a Left slider moves its Right twin too.
5. Click **Randomize** for a few random face units.
6. Click **Reset** for the neutral face (all units 0).

Left and Right are the subject's own left and right.

## Switch on the GNM head (Head tab)

<img src="../img/panel_head.png" alt="Head tab with the GNM head on" width="320">

1. Open the **Head** tab.
2. Tick **Use GNM head**.
3. The first time, a **GNM head** dialog asks to download Google's GNM v4
   model (~87 MB from Hugging Face, Apache-2.0). Click **Download**. It
   installs inside the module folder.
4. Anny's head is replaced by the GNM head, aligned to the body, stitched
   at the neck and skinned to Anny's skeleton. The status line says
   "GNM head on."

Untick **Use GNM head** to get Anny's own head back.

### Shape the face

GNM's sliders are a statistical basis ordered by importance: `m0` is the
broadest change. Each goes from −3 to 3 standard deviations. The panel shows
the first modes of each region; all of them are scriptable
(see [Scripting](06-scripting.md)).

1. Under **Identity**, expand **head**, **eyes** or **teeth** and drag the
   sliders. This is who the person is.
2. Under **Expression**, expand a region (left eye region, right eye
   region, lower face region…) and drag. This is the face
   they are making. With **Symmetry** ticked, a left-eye mode also moves
   the matching right-eye mode.
3. **Randomize** in either block rolls every mode of that block. The number
   box next to it is the amount, in standard deviations.
4. **Reset** in either block puts all its modes back to 0, the average.

The Face tab's ARKit actions add on top of the GNM expression.

### Fit to the body

If the head sits too high, too far forward, or looks too big:

1. Expand **Fit to the body** at the bottom of the Head tab.
2. Adjust **Scale** (head size relative to the automatic eye-distance fit),
   **Up/Down** and **Fwd/Back** (cm), and **Pitch** (tilt, in degrees).

![Neck blend between the GNM head and the Anny body](../preview_neck.png)

## Import a face from gnm-maya

Use this when you made a head in
[gnm-maya](https://github.com/enriquevelmai/gnm-maya) and want it on an Anny
body. Both plugins use the same GNM head, so the face transfers 1:1.

1. Have the gnm-maya head in the same scene. If there are several, select
   the one you want.
2. In the **Head** tab, click **Import from gnm-maya**.
3. The GNM head switches on if it was off, and takes the identity and
   expression of that head.

Only the identity and expression numbers come across. A masked sculpt layer
on the gnm-maya head is not transferable; the status line tells you when
that happens.

**gnm-maya heads only.** Since gnm-maya 2.0 a scene can also hold GNM
*bodies*. **Import from gnm-maya** ignores them: a GNM Body has different
identity numbers than a GNM Head, so they would mean nothing here. If the
scene only has GNM bodies, the button reports "No gnm-maya head in the
scene."

### anny-maya or gnm-maya?

- **gnm-maya** is Google's head and Google's full body (GNM Body).
- **anny-maya** is NAVER's Anny body, optionally wearing a GNM head.

Pick Anny for its age and build range, from babies to the elderly, and its
MakeHuman-style controls. Pick GNM Body for Google's own body with its
matching head. anny-maya's hybrid (Anny body + GNM head) is unchanged by
gnm-maya 2.0.

## Get a face from a photo

**From Photo…** gives the GNM head the face of the person in a photo, using
Google's GNM face tracker. It runs on your computer. Your pictures are never
uploaded.

1. In the **Head** tab, choose the options on the **Photo** row:
   - **With expression**: also copy the face the person is making in the
     (first) photo. Off = their neutral face.
   - **Track tongue**: also follow the tongue when it shows.
2. Click **From Photo…**.
3. The first time, a dialog offers a one-time install of the face tracker
   and its packages (about 310 MB, a few minutes). Click **Install**.
4. Choose one photo, or several photos of the same person for a better
   likeness (PNG, JPG, BMP or WebP).
5. If **Track tongue** is ticked, the first time a dialog offers Google's
   large face model (1.9 GB, several minutes). Click **Download**, or
   **Without tongue** to carry on without it.
6. Wait about half a minute. Press **Esc** to cancel.
7. The GNM head switches on if needed and takes the fitted face.

Use a photo where the whole face is visible and well lit. With **With
expression** ticked, the ARKit actions of the Face tab go back to 0: they
would add on top of the fitted expression.

## What you get

- One watertight mesh: Anny's body with the GNM head, one skeleton.
- Face tab, Pose tab and **Bake Rig** all keep working with the GNM head
  (see [Pose, rig and export](04-pose-rig-and-export.md)).
- Everything is saved in the body's `annyState`, like the rest.

## If something goes wrong

- **"No gnm-maya head in the scene."** The scene has no gnm-maya head, or
  only GNM bodies. Create or import a gnm-maya *head* first.
- **The Face tab is greyed out with a note about a GNM data update.** Your
  GNM files predate GNM v4. In the Head tab, untick and tick
  **Use GNM head** and accept the download.
- **"No face found."** Use a photo where the whole face is visible and well
  lit.
- **"The fit did not converge."** Try a clearer picture.
- **"Could not download … from huggingface.co".** The connection dropped
  too often. Try again: downloads resume where they stopped.
- **From Photo says it needs Python 3.12 or newer (Linux/macOS).** Install
  Python 3.12+ (python.org or your package manager) and try again.
- **"Could not replace … runtime (a file in it is in use)."** Restart Maya
  and click **From Photo…** again.
- **The head does not line up with the neck.** Use **Fit to the body**.

Next: [Pose, rig and export](04-pose-rig-and-export.md).
