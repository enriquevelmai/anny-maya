# 4. Pose, rig and export

Guides: [1 Install](01-install.md) · [2 Your first body](02-your-first-body.md)
· [3 Face and GNM head](03-face-and-gnm-head.md) ·
**4 Pose, rig and export** ·
[5 Updating and troubleshooting](05-updating-and-troubleshooting.md) ·
[6 Scripting](06-scripting.md)

The live body is driven by the panel. To animate it in Maya or send it to
another application, you bake it into a plain Maya rig.

## Pose the body (Pose tab)

<img src="../img/panel_pose.png" alt="Pose tab" width="320">

1. Open the **Pose** tab.
2. Click a preset to place the arms:
   - **Neutral** — Anny's reference A-pose.
   - **T-Pose** — arms straight out, aimed for this body's proportions.
   - **Arms Down** — relaxed arms along the body.

   Presets change the arm bones only (clavicle to fingers). Other bones keep
   their rotations.
3. Pick a bone in the tree on the left. The groups are **Spine & Head**,
   **Left Arm**, **Right Arm**, **Left Hand**, **Right Hand**, **Left Leg**,
   **Right Leg**, **Left Toes** and **Right Toes**. Posed bones are shown in
   bold.
4. Drag **Rotate X**, **Rotate Y** and **Rotate Z** (−180° to 180°). The
   rotations are about Maya's world axes at the neutral pose (Anny's
   `local-ref` parameterization), so X/Y/Z mean the same for every bone.
5. With **Symmetry** ticked, a `.L` bone also poses its `.R` twin, mirrored.
6. To copy one side onto the other afterwards, click **Mirror L→R** or
   **Mirror R→L**.
7. **Reset Bone** zeroes the selected bone. **Reset** (top right) zeroes
   every rotation and the root position.
8. To move the whole body, expand **Root position (cm)** and drag
   **Move X**, **Move Y**, **Move Z**.

## Bake a rig (Animate tab)

<img src="../img/panel_animate.png" alt="Animate tab" width="320">

1. Open the **Animate** tab.
2. Under **Bake Rig**, choose the options:
   - **52 ARKit face shapes** — one blendShape target per ARKit action
     (`eyeBlinkLeft`, `jawOpen`…), keyframable, mocap-ready. With a GNM
     head the box reads **52 ARKit + GNM expression**.
   - **Apply current pose** — pose the new joints like the panel. Untick it
     to get the bind pose.
   - **GNM modes/region** (GNM head only, 0–10) — also bake the first N GNM
     expression modes of each region as blendShape targets.
3. Click **Bake Rig**. The status line reports "Baked rig: …" and the new
   mesh is selected.

You can also select a body and choose
**Anny ▸ Bake Selected Body to Rig**.

The body shape is baked into the rig: the skeleton depends on the shape, as
in Anny itself. To change the shape, edit the live body and bake again.

### What the rig contains

- A group `<body>_rig_grp` with the mesh `<body>_rig` and the skeleton.
- The 104 joints of the `anny` rig, at Anny's rest frames. Bone names
  become Maya-safe: `upperarm01.L` is the joint `upperarm01_L`.
- A skinCluster with Anny's own weights (classic linear skinning = Anny's
  LBS, so it matches the panel to ~1e-5 cm).
- A blendShape with the 52 ARKit targets, set to the panel's current face.
- With a GNM head: still one mesh and one skinCluster. The 52 ARKit targets
  are built on the GNM head, with the same names, plus one target for the
  current GNM expression (`gnmExpression`) and the optional GNM modes.

The rig needs no Anny runtime. It is ordinary Maya: key the joints and the
blendShape weights.

## Rig tools

Expand **Rig tools**. Select a baked rig first (otherwise the last baked
one is used).

- **Bind Pose** — zeroes the rig's joint rotations. The root keeps its
  place.
- **Panel Pose → Rig** — poses the rig's joints like the panel. The rig
  must have been baked from the same body shape.

## Export to FBX

1. Select the baked rig (or leave the last baked one).
2. Click **Export Rig (FBX)…** or choose
   **Anny ▸ Export Selected Rig (FBX)...**.
3. Pick a file name. A dialog confirms "Exported: …".

The FBX carries the mesh, the skeleton, the skinCluster and the blendShape
targets, so it opens in game engines and other applications.

## Static copy

**Static Copy** duplicates the current body as a plain mesh named
`<body>_copy`, with no link to Anny: the panel no longer drives it. Use it
for a sculpt base or a still.

## What you get

- A self-sufficient rigged character in the scene, posed and expressed
  like the panel.
- An `.fbx` file with skin and face shapes.
- The live body is untouched. Keep editing it and bake again when needed.

## If something goes wrong

- **"Select a baked Anny rig (Animate > Bake Rig) first."** Export and the
  rig tools need a baked rig. Bake one, or select the rig mesh.
- **"Select an Anny body first."** The menu item
  **Bake Selected Body to Rig** needs a live body selected, not a rig.
- **Panel Pose → Rig gives a broken pose.** The rig was baked from a
  different body shape. Bake a new rig.
- **Neutral did not zero the spine or legs.** Presets only move the arms.
  Click **Reset** to zero everything.

Next: [Updating and troubleshooting](05-updating-and-troubleshooting.md).
