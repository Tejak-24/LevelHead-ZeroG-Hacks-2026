# LevelHead: final engineering audit

All checks were run against the **final** files in [`models/`](../models/) and [`slicer/`](../slicer/), and the G-code PrusaSlicer 2.7.2 produces from that 3MF. The verification scripts and raw logs are in the complete submission package.

**Status labels**
- **PASS**: verified on the final geometry or G-code.
- **FAIL**: the check failed. Any FAIL listed here was fixed by a documented change and then re-checked.
- **UNVERIFIED**: needs a physical print or a test that hasn't been done.

**Evidence labels**
- **G**: geometric check on the CAD/STL/G-code.
- **C**: calculation from a model.
- **E**: estimate with assumed material values.
- **P**: physical test. *There are none.*

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Conflicting per-layer gap (0.000 mm at z = 3.5 vs 0.399 mm at z = 12) | **Previous log: FAIL (analysis error). Now: PASS.** The 0.000 was a mesh-slicing artifact. The cutting plane z = 3.5 mm passes exactly through vertices of the stop-lug faces, and the old script measured distance over open linework, so one degenerate segment produced 0.000. Exact CAD 3D distance is 0.500 mm, which is the floor for any section. Exact CAD sections at all 200 slicing planes give a minimum of 0.500 mm (0.600 at z = 3.5). The same plane offset by 0.0001 mm gives 0.600. | G, `A1_layer_gap.txt` |
| 2a | Three gimbal bodies print as separate, self-supporting parts | **PASS.** The final G-code, rasterised at each extrusion's real width and traced layer to layer, contains exactly 3 separate gimbal bodies: sleeve (550 layers), inner ring (100) and frame (170). The other single-layer regions are skirt and brim. All three start on the bed. **0 islands start without support** on the whole plate (clamp and strap included). | G, `A2*.txt` |
| 2b | Pivot clearance maintained through every layer | **PASS (after change M4).** In CAD: ≥ 0.500 mm at every slicing plane. In the G-code: ≥ **0.34 mm** between different bodies' extrusion edges (±0.05 mm), smallest at the pivot plane. Before M4 (0.40 mm CAD clearance) the G-code gap was **0.27 mm**, so the clearance was raised to 0.50. | G, `pre_fix/` vs `A2_gcode_bodies.txt` |
| 2c | Pivots actually free after printing | **UNVERIFIED.** 0.34 mm extrusion gaps are typical for working print-in-place joints, but only a print can confirm it. | P (none) |
| 3a | Dovetail fit | **PASS.** 0.25 mm flank clearance, 0 mm³ overlap, free to lift off over 40 mm, captured in ±X and ±Y, rail bottoms on the slot end (gravity seat). The rail now starts on the bed (M7). | G, `A3_clamp.txt` |
| 3b | Ratchet pawl geometry | **PASS.** Tooth engages 0.65 of 0.8 mm. The pawl plate (1.8 × 11 × 30 mm) is attached only at its root (the clamp splits into 3 pieces below the root). Relief gap 1.2 mm > 0.70 mm deflection needed. Locking-face and ramp directions match the strap teeth. | G |
| 3c | Flexure strain | **PASS (calculated).** Peak bending strain 1.56 %, versus ~4 % yield for PETG. Fatigue life is **UNVERIFIED**. | C, E |
| 3d | Strap engagement, 22–35 mm bars | **PASS.** Every bar size seats on both V faces with 0 overlap. Strap length from head to pawl is 72–96 mm, inside the 22–153 mm toothed span, leaving 69–93 mm of tail. The T-head can't pull through. **Caveat:** bending strain on a 22 mm bar is 4.3 %, at PETG's yield, so the strap may take a permanent set on the smallest bars. | G, C |
| 3e | Clamp holding torque (~0.9 N·m, needs ~32 N strap tension) | **UNVERIFIED.** Estimate only (μ = 0.35 assumed). | E |
| 4 | Final 3MF matches the final STL geometry | **PASS.** 3 objects, identical triangle counts (26 520 / 140 / 828), identical volumes, maximum surface deviation 0.00001 mm, no rotation. PrusaSlicer moved the whole plate by (+5.44, +5.00) mm. The print-orientation STLs equal the plate STLs up to translation. The embedded config matches the `.ini`, plus a per-object clamp brim. | G, `A4_3mf_vs_stl.txt` |
| 5 | CAD feature-tree evidence | **PASS, with a clear label.** The model is **CadQuery code-CAD**. `09a` shows the parametric source (named parameters) running in CQ-editor. `09b` shows the feature steps as named objects. `09c` is the ordered operation tree generated automatically from `levelhead.py`. **There is no native FreeCAD feature tree.** Running FreeCAD wasn't permitted in this environment. Importing the STEP into FreeCAD would only give dumb solids with no history. | G |
| 6a | Assembled interference | **PASS.** 0 mm³ between all 6 part pairs at rest. A 22, 25.4 or 35 mm bar touches nothing, at rest or at all four stop corners. A 16 oz cup, a can and a 500 ml bottle touch nothing at any stop combination. | G, `A6`, log |
| 6b | Unsupported geometry | **Before M7: FAIL. Now: PASS.** The old rail began as a 0.38 mm line in mid-air at z = 7.8 mm. Now: 0 unsupported islands in the G-code. Remaining overhangs: stop-notch roofs (chords 8.4 and 10.2 mm, bridged), the dovetail-slot roof in the frame (3 mm deep, closed on 3 sides) and the strap-slot roofs in the clamp (1.6 and 2.6 mm). | G |
| 6c | Rotation range and stops | **PASS.** Roll stops at ±20° (no other contact until > 26°). Pitch stops at ±28° (no other contact to 36°). Combined ±19.5° / ±27.5° is clear. | G |
| 6d | Centre of gravity with filled cups | **PASS (calculated).** CoG sits 31–50 mm below the pivot for cans and 12 / 16 oz cups. A 500 ml bottle is only 10 mm below, so it's marginal. | C |
| 6e | Levelling accuracy (~2°), settling period (~0.5 s) | **UNVERIFIED** (estimates, assuming μ = 0.3). | E |
| 9 | Drink retention (M8): grip, strain, printability, no side effects | **PASS (geometry and calculation). Real-world retention UNVERIFIED.** The leaves stay inside the bore (0 mm³ with ring and frame). The gimbal and stop results are unchanged. Leaves need no supports (45° growth from the wall, 0.4 mm² of horizontal ledge in total). The G-code still shows 3 separate bodies and 0 unsupported islands. Calculated per leaf: can 10.3 N at 1.86 % strain, 12 oz cup 5.0 N, 16 oz cup 3.6 N, 500 ml bottle 8.2 N. Containers narrower than Ø61 mm at 12 mm above their base aren't gripped. Estimated lift-off threshold rises from 1 g to 2.2–5.0 g (μ = 0.35 assumed). Insertion and removal forces, paper-cup denting, and long-term leaf set are untested. | G, C, E, `A7_retention.txt` |
| 7 | Every modification documented, outputs regenerated | **PASS.** See `CHANGELOG.md` M1–M8. That includes M1–M3, which went into the earlier package without being listed. | — |
| 8 | README honesty | **PASS.** Each claim carries its evidence label. Nothing is described as physically tested. | — |

**Final slice from the 3MF:** 275.8 g PETG, 16 h 24 min. Settings: 0.20 mm layers, 4 perimeters, 20 % gyroid infill, no supports, 5 mm brim on the clamp only, elephant-foot compensation 0.2 mm.
