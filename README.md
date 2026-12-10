# Blaya

![Blender](https://img.shields.io/badge/Blender-5.2%2B-7fd3ff?style=flat-square) ![Type](https://img.shields.io/badge/Blender-extension-ff8fa3?style=flat-square) ![Python](https://img.shields.io/badge/language-Python-c4a7ff?style=flat-square) ![Version](https://img.shields.io/github/v/release/berczeller/Blaya?style=flat-square&label=version&color=ffc36b) ![License](https://img.shields.io/badge/license-GPL--3.0--or--later-6fd6a0?style=flat-square)

---

I came to Blender from Maya and used Maya Config Pro for years, until version 2.4 started checking its license with Gumroad on every launch and switched off tools like quad view whenever the check failed or I was offline. It also shipped a frozen copy of Blender 4.3's keymap, so in Blender 5.x dozens of shortcuts pointed at operators that no longer exist. Blaya is my own take, written as a small patch on Blender's current default keymap so new Blender shortcuts survive upgrades.

## Features

### Navigation and views

- Maya navigation with Alt+LMB orbit, Alt+MMB pan, Alt+RMB dolly, Alt+wheel zoom and F to frame.
- Space tap toggles perspective/orthographic, Space hold opens a view pie with ortho views, Quad View, splits and camera.
- A label shows the view name and axis after each view change.
- Leaving Quad View maximizes the pane under the mouse.
- Axis indicator presets for Blender's navigation gizmo.

### Modeling

- QWER tools and a right-click marking menu with component modes, isolate, shading, selection, create, freeze/reset transforms and pivot tools.
- Hold E and tap X, Y or Z to type an angle, and each selected object turns around its own origin.
- Non-destructive smooth preview on 1 / 2 / 3 that never touches your mesh data or your Subdivision modifiers.
- Pivot editing on D + V / C / F / G / X with a move gizmo that snaps to vertices, edge midpoints, face centers or the grid.
- Clipping Tool (Shift+C) from Hammer and s&box: draw a line to cut or split the selected meshes, with capping, live preview, length/angle readout and in-tool undo.
- Smart Vert (4 in Edit Mode): merge at the last vertex, the mouse or the center, merge or connect two paths, vertex bevel, and Slide Extend with edge and face snapping.
- Set Empty puts the selected objects under an Empty at the world center with transforms applied, named after them without the `_LOD<n>` suffix.
- Reset Position puts a Set Empty group back at the world center after you moved it around.
- To Collection turns the selected Empties into collections with the same names.
- Hiding an Empty hides everything parented under it, like a collection.

### UV Editor

- QWER tools, smart click selection and 1 to 5 select modes (vertex, edge, face, island, smart).
- A UV marking menu with unwrap, split, stitch, straighten, align, seams, pack and pivot placement.
- Moving faces in Face or Island mode detaches them so their neighbours don't stretch.
- Shift+W straightens the selection on its average, horizontal or vertical.
- UV Island mode in the 3D View marking menu: the island under the mouse lights up and a click selects it whole.

### Files and export

- Save pie on Ctrl+S with incremental save, previous / next file, revert, import / export, append / link, purge and clean out.
- Auto Save keeps a copy every 30 seconds while the file has changes, and keeps the newest 20 per project.
- Unity Export writes one FBX per Empty, mesh or collection in an export list, with rotation 0 and scale 1, and checks each one for common Unity problems first.
- No DRM, no network access, no telemetry.

## Requirements

- Blender 5.2 or newer (developed and tested on 5.3).

## Install

1. Download `Blaya-<version>.zip` (for example `Blaya-0.9.0.zip`) from [Releases](https://github.com/berczeller/Blaya/releases).
2. In Blender, open **Edit > Preferences > Get Extensions**, click the dropdown in the top right, pick **Install from Disk** and select the zip.
3. Enable **Blaya**, open its preferences and click **Activate Blaya Keymap** (or pick *Blaya* in **Preferences > Keymap**).

> [!NOTE]
> GitHub's automatic "Source code" archives are not installable extensions. Use the `Blaya-<version>.zip` asset.

Blaya writes one file outside its own folder, `scripts/presets/keyconfig/Blaya.py`, so the keymap shows up in Blender's keymap list.

## Usage

- Right-click opens the marking menu. Set Empty, Reset Position and To Collection sit at the bottom of its toolbox in Object Mode, UV Island mode in its top-left slot.
- Unity Export lives in the Ctrl+S pie (top-right) and in the sidebar's Blaya tab: add roots to the list, then Export All.
- The Clipping Tool shows its keys in the bottom-left corner while it runs.
- Space bar behaviour, colours, snap radii, auto save and Unity Export defaults are in the add-on preferences.
- Every keymap change lives in [`keymap_patch.py`](keymap_patch.py). It's plain data and safe to edit.

## Hotkeys

### 3D View

| Key | Action |
|---|---|
| Alt+LMB / Alt+MMB / Alt+RMB | Orbit / pan / dolly |
| Alt+wheel, wheel | Zoom |
| F / Alt+F | Frame selected in all Quad View panes / in this pane |
| Shift+F, Home | Frame everything (Shift+F also resets the 3D cursor) |
| Space (tap / hold) | Perspective/orthographic / view pie |
| Alt+E | Isolate selection |
| Q / W / E / R | Select / Move / Rotate / Scale tool |
| Hold E + X / Y / Z | Rotate by a typed angle (Object Mode) |
| RMB | Marking menu |
| Ctrl+RMB | Blender's context menu |
| Shift+RMB | Component tools menu (Edit Mode) |
| Shift+. / Shift+, | Grow / shrink selection |
| Double-click | Loop select (Edit Mode) |
| Ctrl+V | Toggle vertex snapping |
| 1 / 2 / 3 | Smooth preview off / on / smooth |
| X | Delete by the current select mode, no menu (Edit Mode) |
| Ctrl+E, Ctrl+double-click | Extrude along normals |
| G | Fill / make face |
| Alt+M | Merge |
| O / Alt+O | Proportional editing / connected only |
| Shift+C | Clipping Tool (Object Mode) |
| 4, Shift+4, Alt+4, Ctrl+Alt+4, Shift+Alt+4 | Smart Vert: merge at last / center, merge paths, connect paths, Slide Extend (Edit Mode) |
| D + V / C / F / G / X | Edit the pivot, snapping to vertices / edge midpoints / face centers / grid / free |
| Ctrl+S | Save pie |
| Shift+Q | Quick Favorites |
| Shift+W / Shift+E / Shift+R | Key location / rotation / scale |
| I | Insert keyframe menu |
| M, Ctrl+G | Move to collection |
| Ctrl+D | Toggle 3D cursor overlay |

### UV Editor

| Key | Action |
|---|---|
| Q / W / E / R | Select / Move / Rotate / Scale tool |
| 1 / 2 / 3 / 4 / 5 | Vertex / edge / face / island / smart select mode |
| Double-click | Select an island |
| RMB | UV marking menu |
| Shift+W | Straighten on the average |
| Shift+RMB | Place the 2D cursor (left-click no longer moves it) |
| D + V / C / F / G / X | Edit the pivot with snapping |

### Tool keys

Quick rotation (hold E + X / Y / Z, Object Mode):

| Key | Action |
|---|---|
| Digits, `-`, `.` or `,` | Type the angle (`-` flips the sign) |
| Enter, click | Apply |
| Esc, RMB | Cancel and restore |
| X / Y / Z | Switch the axis |

Clipping Tool (Shift+C, Object Mode):

| Key | Action |
|---|---|
| Drag LMB | Draw the cut line, or drag one of its ends |
| Shift+X | Keep side A / side B / both |
| C | Capping on / off |
| Enter / Space | Apply and exit / apply and keep cutting |
| Ctrl+Z | Undo the last cut of this session |
| Esc, RMB | Exit |

Smart Vert (Edit Mode):

| Key | Action |
|---|---|
| 4 | Merge at the last selected vertex, or at the one nearest the mouse after a box select; vertex bevel on a single vertex |
| Shift+4 | Merge at the center |
| Alt+4 | Merge paths: select 4 vertices in order and the 1st-2nd path merges onto the 4th-3rd |
| Ctrl+Alt+4 | Connect the same two paths |
| Shift+Alt+4 | Slide Extend towards the last selected vertex |

UV Island mode (3D View marking menu):

| Key | Action |
|---|---|
| Click / Shift+click | Select / toggle the island under the mouse |
| Ctrl+click / Ctrl+Shift+click | Remove / add the island |
| Box, lasso, Select All | Rounded to whole islands |

Save pie (Ctrl+S):

| Slot | Contents |
|---|---|
| Left / Right / Bottom | Open, Save, Save As (Alt: save a copy) |
| Bottom-left / Bottom-right | New, Incremental Save (`name_009` to `name_010`) |
| Top | Recent files, folders, Revert, Auto Save, export formats, previous / next .blend, Append, Link, Purge, Clean out |

## Known limits

- Blaya changes hotkeys in the 3D View, the UV Editor, the node editors (Alt+MMB pan) and a few animation editors. Other editors keep Blender's defaults, and Alt+RMB in the node editors stays with Node Wrangler.
- The Clipping Tool cuts the base mesh (modifiers are re-evaluated afterwards) and cap faces have no UVs.
- Pivot snapping uses the base meshes of visible objects, not their evaluated result.
- Set Empty applies location, rotation and scale, and gives objects that share mesh data their own copy first.
- While UV Island mode is on, Blender's own auto save waits. If it's enabled, Blaya takes an auto save copy instead at the same interval.
- Unity Export is for static props: a root with a rig or animation is skipped. Hidden objects are exported, objects with Disable in Renders are not, and a read-only FBX is reported instead of overwritten.
- An Empty root is written as the FBX's top node, with its objects under it. Roots named `*_COL` export without smoothing and vertex colours; other meshes export their colours in sRGB, active colour attribute first.
- Each export root remembers the folder, scale settings, whether its Empty is written and the object names of its first export, so the file keeps the same size and structure. Empty roots exported with Blaya 0.8.0 keep their structure without the Empty. Use Forget (the unlock button) to change them.
- Blender can't set Unity's import settings. Check Scale Factor, Animation Type None, Import Animation off and material remapping on the Unity side.

## Credits

**Author:** Tom Berczeller

- Navigation and hotkeys inspired by Autodesk Maya's defaults.
- Inspired by Maya Config Pro by Form Affinity. Blaya is an independent implementation written from scratch; its hotkey layout mirrors the one I got used to, rebuilt as a patch on Blender's default keymap.
- Clipping Tool inspired by the clipping tool in Valve's Hammer editor and in s&box.

## License

Released under the [GNU General Public License v3.0 or later](LICENSE) (GPL-3.0-or-later), © 2026 Tom Berczeller.
