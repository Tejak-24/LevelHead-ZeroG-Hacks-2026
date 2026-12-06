# LevelHead: a drink holder that levels itself using gravity
**Zero-G Hacks 2026, theme: DEFYING GRAVITY** · fully 3D-printed · no screws · bars 22–35 mm

![LevelHead](images/thumbnail.jpg)

| The bar tilts, the drink stays level | Centre of gravity below the pivot |
|---|---|
| ![theme](images/02_theme_tilted_bar_cup_stays_level.jpg) | ![cog](images/03_section_pivots_cog.jpg) |
| **3 prints, 0 fasteners** | **Printed retention leaves** |
| ![exploded](images/06_exploded.jpg) | ![leaves](images/10_retention_leaves_top.jpg) |

## Download and print
| File | What it is |
|---|---|
| [`models/LevelHead_A_gimbal_print-in-place.stl`](models/LevelHead_A_gimbal_print-in-place.stl) | Gimbal: sleeve, inner ring and frame **printed already assembled** (rim-down) |
| [`models/LevelHead_B_clamp_body.stl`](models/LevelHead_B_clamp_body.stl) | Clamp: V-block, ratchet pawl and dovetail rail |
| [`models/LevelHead_C_ratchet_strap.stl`](models/LevelHead_C_ratchet_strap.stl) | Toothed strap, 22–35 mm bars |
| [`models/`](models/) `*.step` | The same parts as STEP files, plus the assembled model |
| [`slicer/LevelHead_v2_plate_PETG_0.2mm.3mf`](slicer/LevelHead_v2_plate_PETG_0.2mm.3mf) | PrusaSlicer project: one plate, PETG, 0.2 mm, no supports, ~276 g, ~16.4 h |
| [`cad/levelhead.py`](cad/levelhead.py) | Parametric CadQuery source |
| [`video/LevelHead_hype_51s.mp4`](video/LevelHead_hype_51s.mp4) | 51-second demo video |
| [`docs/AUDIT_REPORT.md`](docs/AUDIT_REPORT.md) · [`docs/CHANGELOG.md`](docs/CHANGELOG.md) | Engineering audit (PASS / FAIL / UNVERIFIED) and every design change |

GitHub previews the STL files in 3D in your browser. Click any `.stl` to view it.

## Video
[`video/LevelHead_hype_51s.mp4`](video/LevelHead_hype_51s.mp4): 51-second demo (rendered from the CAD model, ideal frictionless motion; not footage of a physical print).

## Slicer proof (PrusaSlicer 2.7.2)
| Full plate preview | Layer at the pivot plane (3 separate bodies) | Print settings |
|---|---|---|
| ![plate](images/08a_slicer_preview_full.jpg) | ![layer](images/08b_slicer_layer64_pivot_plane.jpg) | ![settings](images/08c_slicer_print_settings.jpg) |

PETG · 0.2 mm layers · 4 perimeters · 20 % gyroid · **no supports** · 5 mm brim on the clamp only · ~276 g · ~16 h 24 min

## CAD renders
| | |
|---|---|
| ![hero](images/01_hero.jpg) | ![pivot](images/04_pivot_closeup_section.jpg) |
| Hero view | Cone pivot cross-section (0.5 mm print-in-place clearance) |
| ![stop](images/05_roll_stop_section.jpg) | ![clamp](images/07_clamp_section.jpg) |
| Rotation stop: lug in sector notch | Clamp cross-section: V-block, strap, bar range |
| ![cutaway](images/11_retention_leaves_cutaway.jpg) | ![tree](images/09b_feature_steps_in_CQ-editor.jpg) |
| Retention leaves (45° lead-in) | CAD feature steps in CQ-editor |


LevelHead clamps onto a walker, wheelchair push handle, stroller or bike bar and keeps a drink upright. The bar can pitch and roll, but the cup stays level. Nothing powers it except gravity. The drink hangs in a two-axis gimbal with its centre of gravity below the pivot, so it acts as a self-righting pendulum. Everything is 3D-printed. There are no screws, glue, tape, bearings or springs.

> **What has and hasn't been verified.** Nothing has been physically printed or tested. Each claim below is labelled:
> **[G]** geometric check on the final CAD, STL or slicer G-code · **[C]** calculation · **[E]** estimate with assumed material values.
> Full results: [`docs/AUDIT_REPORT.md`](docs/AUDIT_REPORT.md) (PASS / FAIL / UNVERIFIED per check), [`docs/CHANGELOG.md`](docs/CHANGELOG.md) (every model change), the full raw verification log is in the complete submission package.

## How it works
1. **The pendulum.** The sleeve hangs from two 45° cone pivots on the X axis inside an inner ring. The inner ring hangs from two cone pivots on the Y axis inside the frame. Both axes cross 12 mm below the rim.
2. **CoG below the pivot.** Drinks rest on a 45° seat at the bottom of a 110 mm deep sleeve that tapers from 92 to 72 mm. The swinging system's CoG ends up 31–50 mm below the pivot for cans and paper cups **[C]**, so tilting the bar creates a restoring torque.
3. **Mechanical stops.** Sector lugs ride in sector notches. Their faces meet flat at **±20° roll and ±28° pitch**, before any other part can touch **[G]**.
4. **Adjustable clamp.** A 90° V-block self-centres round bars from **22 to 35 mm** **[G]**. A printed toothed strap with a one-way flexure pawl pulls the bar into the V. The gimbal hangs on a dovetail rail: lift it straight off to wash it, and gravity seats it again **[G]**.

5. **Drink retention (added after the prior-art review).** Four printed flexure leaves just above the seat grip the base of cans, bottles and paper cups. Their upper edges slope at 45°. That slope guides the drink in and lets the leaves print without supports. **[G]** geometry and printability. **[C]** grip: 3.6–10 N per leaf. **[E]** lift-off threshold rises from 1 g to roughly 2–5 g. Untested.

## Prior art: what's established and what we contribute
Gravity-levelled two-axis gimbal cup holders for wheelchairs, walkers and bikes **already exist**. Examples include RAM's self-levelling cup holder (two pivots, a tube clamp, sold for wheelchairs and scooters), Permobil's self-levelling cup holder, a US patent for a gimbal cup holder on a walking aid, and many free 3D-printable designs. Those designs already include print-in-place two-axis gimbals, dovetail mounts and zip-tie or strap clamps. **We don't claim the concept or any single feature as new.**

What this entry contributes is documented engineering on a fully printed version:
- a calculated centre of gravity for real containers, which found that tapered cups jammed high can flip a gimbal, and sizing the sleeve to prevent it
- rotation stops whose faces meet flat, checked in CAD so they engage before anything else can touch
- print-in-place checked against the real slicer toolpaths, not just CAD clearances
- printed retention leaves that address a failure the prior designs report (drinks bouncing out over bumps)

## Prints (one 250 × 210 mm plate, PETG)
| Part | Orientation and reason |
|---|---|
| A. Gimbal: sleeve, inner ring and frame, **printed already assembled** | Rim face-down, so all three bodies start on the bed. Cone pins and sockets are 45°, so they need no supports. 0.5 mm clearance. |
| B. Clamp body | Bar axis vertical. The pawl flexure bends within layers, never across them. The dovetail rail runs full width, so it starts on the bed. 5 mm brim on this part only. |
| C. Ratchet strap | Flat, teeth up. Tension runs along the extrusion lines. |

**PrusaSlicer 2.7.2 project included:** 0.4 mm nozzle · 0.20 mm layers · 4 perimeters · 5 top / 4 bottom layers · 20 % gyroid · **no supports** · brim on the clamp only · elephant-foot compensation 0.2 mm · PETG 240 / 85 °C → **275.8 g, 16 h 24 min** **[G]**. PETG is chosen because PLA softens near 55–60 °C, which a hot drink would reach.

## Verification summary
| | Result | |
|---|---|---|
| Pivot clearance | 0.50 mm in CAD at every slicing plane. **≥ 0.34 mm** between different bodies' extrusions in the real G-code. | G |
| Print-in-place | The G-code contains exactly 3 separate gimbal bodies, each starting on the bed. 0 unsupported islands on the whole plate. | G |
| Interference | 0 mm³ for every part pair at rest, at the stops, and with 22 / 25.4 / 35 mm bars and with cups, cans and bottles | G |
| Swing | ±20° roll / ±28° pitch to the stops. Next possible contact > 26° / 36°. | G |
| 3MF vs STL | Identical meshes (max deviation 0.00001 mm) | G |
| Clamp | Dovetail 0.25 mm clearance, captured, lifts off freely. Pawl engages 0.65 mm. Strap engages on every bar 22–35 mm. | G |
| Pawl strain | 1.56 % peak (PETG yield ≈ 4 %) | C |
| Retention leaves | Inside the bore only. Gimbal results unchanged. No supports needed. Grip 3.6–10 N per leaf at 0.7–1.9 % strain. | G, C |

## Centre of gravity with real drinks [C]
Pivot at z = −12 mm. Masses come from the slicer (sleeve 134 g including the leaves, ring 41 g). Liquid CoG is computed for the real cup taper. *h* is the distance of the CoG below the pivot, so positive means it rights itself.

| Container | Mass (g) | h roll (mm) | h pitch (mm) | Levelling error* | Verdict |
|---|---|---|---|---|---|
| 355 ml can, full | 504 | 33.6 | 31.0 | ~2.2° | Stable |
| 355 ml can, half | 327 | 49.7 | 44.0 | ~1.5° | Stable |
| 12 oz paper cup, 320 ml | 466 | 45.8 | 42.0 | ~1.6° | Stable |
| 16 oz paper cup, 430 ml | 578 | 35.6 | 33.1 | ~2.0° | Stable |
| 500 ml bottle, full | 654 | 10.5 | 9.8 | ~7° | **Marginal: not recommended** |
| Empty | 134 | 36.7 | 27.7 | ~2.0° | Stable |

\*[E] Pivot friction with μ ≈ 0.3 assumed. Settling period ≈ 0.5 s, with no damping apart from that friction.

## Clamp load [E, untested]
A full 16 oz drink about 130 mm from the bar puts roughly 0.9 N·m on the clamp, which needs about 32 N of strap tension (μ ≈ 0.35 assumed). Strap capacity is about 630 N and pawl tooth shear about 1200 N. If the clamp slips, the gimbal still keeps the cup level for up to 28° of slip. Strap bending strain is 4.3 % on a 22 mm bar, so PETG may take a permanent set on the smallest bars.

## Compatible bars [G]
Round tubes **Ø22–35 mm**: 22.2 mm (7/8") stroller handles and bike grips · 25.4 mm (1") walkers and wheelchair push handles · 28.6 · 31.8 · 35 mm.

## Assembly (no tools)
1. Push the strap down through the top-lip slot until the T-head seats.
2. Put the V-block on the bar, wrap the strap around it, feed it down through the buckle and pull the tail tight. To release, pull the tab under the pawl.
3. Lower the gimbal's dovetail receiver onto the clamp rail from above.

## CAD and feature-tree evidence
The model is written in **CadQuery** (Python code-CAD). There is **no native FreeCAD, Fusion or Onshape feature tree**. The parametric history is the code itself:
- [`cad/levelhead.py`](cad/levelhead.py): the full parametric source. Every dimension is a named parameter.
- [`images/09c_parametric_feature_tree_from_source.jpg`](images/09c_parametric_feature_tree_from_source.jpg): the ordered operation list for every `make_*()` function, generated automatically from `levelhead.py`.

## Limitations
- **Not physically printed or tested.** That includes whether the pivots break free after printing, how well it levels, slosh, clamp grip, how well the leaves hold drinks and how hard they are to push past, and strap, pawl and leaf fatigue.
- Cups narrower than about 61 mm near their base aren't gripped by the leaves.
- Tall bottles are only marginally stable. Open drinks rock for about 0.5 s after a jolt.
- Scripts use absolute paths from the build machine (`/home/claude/levelhead`). Edit `sys.path` and the `OUT` paths to rerun them.
