# 2. Your first body

Guides: [1 Install](01-install.md) · **2 Your first body** ·
[3 Face and GNM head](03-face-and-gnm-head.md) ·
[4 Pose, rig and export](04-pose-rig-and-export.md) ·
[5 Updating and troubleshooting](05-updating-and-troubleshooting.md) ·
[6 Scripting](06-scripting.md)

## Open the panel

1. Choose **Anny ▸ Anny Body Panel...**.
2. The panel creates a body and frames it in every viewport. If the scene
   already has an Anny body, the panel takes the selected one (or the first
   one it finds) and restores its sliders.

Three things work everywhere in the panel:

- Hover any control for a short tooltip.
- Double-click a slider to reset it.
- The line at the top left reports what just happened.

## Shape the body (Create tab)

<img src="../img/panel_create.png" alt="Create tab" width="320">

1. Drag the six **Phenotype** sliders:

   | Slider | Range |
   |---|---|
   | **Gender** | 0 = male, 1 = female, blends in between |
   | **Age** | −0.33 newborn, 0 baby, 0.33 child, 0.67 young adult, 1 old |
   | **Muscle** | 0 = min, 1 = max |
   | **Weight** | 0 = min, 1 = max |
   | **Height** | 0 = min, 1 = max |
   | **Proportions** | 0 = ideal, 1 = uncommon body proportions |

2. Open **More phenotypes** for **Cup size**, **Firmness** and the three
   ancestry blend weights (**African**, **Asian**, **Caucasian**; the three
   are normalized).
3. Click **Randomize** for a plausible random adult.
   - Tick **Children** to let it pick any age, from newborn to old.
   - Tick **All phenotypes** to also roll cup size, firmness and ancestry.
4. Click **Reset** to put every phenotype back to 0.5, the average body.
5. Click **New Body** to create another body. The panel now controls the new
   one. The previous one stays in the scene.

## Refine regions (Body tab)

<img src="../img/panel_body.png" alt="Body tab" width="320">

The Body tab holds 254 MakeHuman local changes, from −1 to 1, grouped by
region (Head, Eyes, Nose, Mouth, Torso, Arms, Legs…).

1. Click a region title to expand it.
2. Drag a slider. Its tooltip names what −1 and +1 do.
3. To find a slider, type in the **Filter** box (for example `nose`, `waist`
   or `l-`). Only matching changes stay visible.
4. Click **Randomize** to roll every change in the expanded regions (all
   regions if none is expanded). The number box next to it is the amount:
   values land within ± that number.
5. Inside a region, **Randomize region** and **Reset region** act on that
   region only.
6. Click **Reset** to zero every local change.

## Symmetry

**Symmetry** (top right, on by default) mirrors left/right edits in the
Body, Face and Pose tabs. Move a left-arm slider and the right arm follows.
Untick it to edit one side.

## History

The **◀ ▶** buttons at the bottom left step back and forward through the
last 30 looks. A look is recorded after each button action and each
finished slider drag.

## Display

Click **Display** (bottom right) to:

- show or hide **Eyes**, **Teeth** and **Tongue**,
- pick the skin colour with **Skin Colour…**,
- frame the body in the viewports with **Frame Body**.

## Reset All

**Reset All** returns to the neutral average body: phenotypes 0.5, no local
changes, no expression, neutral pose. If the GNM head is on, it stays on,
at its average face.

## What you get

- One mesh named `anny_body` (numbered if there are several), with Maya
  **standardSurface** materials for skin, eyes and tongue (and teeth with a
  GNM head).
- The body's full state saved on its transform in the `annyState`
  attribute. Save the scene, re-open it, open the panel: every slider comes
  back.

## If something goes wrong

- **You deleted the mesh by accident.** Move any slider. The panel rebuilds
  the body with the current values.
- **The panel edits the wrong body.** Select the body you want, then open
  **Anny ▸ Anny Body Panel...** again.
- **An error dialog appears.** It shows the reason. The full traceback is in
  Maya's Script Editor.

Next: [Face and GNM head](03-face-and-gnm-head.md).
