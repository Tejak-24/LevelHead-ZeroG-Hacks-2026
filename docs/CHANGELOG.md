# LevelHead: change log

Every geometry or process change since the first v2 build, including changes that went into the earlier package without being listed. "Before" and "after" values come from the audit scripts in `audit/`.

| # | When | Change | Why | Effect on geometry | Evidence |
|---|---|---|---|---|---|
| M1 | v2 build, before the first package (undocumented then) | `LUG_PROTRUDE` 2.2 → 3.2 mm | Stop-lug contact face was only 1.2 mm deep | Lug now crosses 2.2 mm into the notch. Stop angles unchanged (20° / 28°). | `check.py`, roll/pitch sweeps |
| M2 | v2 build, before the first package (undocumented then) | Clamp release tab widened from 22 mm to the full 30 mm clamp width | The narrower tab left a 72 mm² downward overhang starting 4 mm above the bed | No functional change | Overhang scan |
| M3 | v2 build | Boolean order changed: pins are unioned before stop notches are cut (ring and frame) | The OpenCascade union failed silently and returned a 0.6 cm³ inner ring | None intended. The ring volume returned to 45.4 cm³ (verified). | `levelhead.py` run log |
| M4 | **Audit** | `PIN_CLEAR` 0.40 → **0.50 mm** (cone pin to socket, normal to surface) | The real G-code showed only **0.27 mm** between the ring's and frame's extrusions at the Y pivots (z = 10.2–11 mm), against 0.40 mm in CAD. PrusaSlicer's Arachne perimeters eat into the gap. | Pins have 0.1 mm more play | G-code gap analysis before/after (full package) |
| M5 | Audit | `levelhead.py` gained a block that runs only inside CQ-editor and shows the five bodies | Needed for the parametric-source screenshot | No geometry change | CQ-editor screenshot |
| M6 | Audit | Plate layout fixed in code (`export.py`, `plate_*.stl`). The project `.3mf` is built from those STLs. Clamp-only brim (outer, 5 mm) added as a per-object setting. | Before, the 3MF was arranged by hand in the slicer GUI and nothing tied it to the STLs | No geometry change. Clamp brim adds 0.3 g. | 3MF vs STL comparison (full package) |
| M7 | **Audit** | Dovetail neck `DT_NECK` 10 → **25 mm**, rail trimmed flush with the clamp sides, frame receiver `RX_W` 30 → **42 mm** | The slicer started the lower tip of the old rail as a **0.38 mm line in mid-air** at z = 7.8 mm, with nothing below it. The rail's lower flank undercuts when the clamp prints on its side. The wider rail now starts on the bed. | Bigger dovetail (stronger). Same 0.25 mm flank clearance and gravity seat. Frame gains 6 cm³. | whole-plate island check: 1 → 0 (full package) |
| M7b | Audit | Per-object 5 mm outer brim on the clamp only | With the M7 rail, PrusaSlicer warned "Low bed adhesion" for the clamp. The new rail starts as a thin strip on the bed before it joins the body at z = 3 mm. | None (brim is trimmed off) | GUI warning gone. No brim around the gimbal (its 1 mm gaps would fuse). |

| M8 | After the prior-art review | **Drink-retention leaves** added to the sleeve: 4 flexure leaves (1.0 mm thick, 13.9 mm free length) near the seat, free tip at Ø61 mm, upper edges sloped 45° | Existing gimbal holders report drinks bouncing out over bumps, and our sleeve had no retention at all | Sleeve +1.1 cm³ (134.3 g printed, was 133.3 g). Gimbal, stops, clamp and clearances unchanged. Plate now 275.8 g, 16 h 24 min. | retention analysis (full package). All checks rerun. |

**Correction to the earlier package:** `verification_log.txt` listed two contradictory per-layer gap results (0.000 mm at z = 3.5 and 0.399 mm at z = 12). The 0.000 came from an analysis error, not real contact. The full diagnosis is in the layer-gap audit (full package). The old linework-based script has been deleted. The log is now regenerated fresh by `run_all_checks.sh` and is never appended to.

All of these were regenerated after the last change: STEP, STL, plate STLs, `.3mf` (rebuilt after M8), G-code, renders, slicer screenshots, CQ-editor screenshots, the video, and the verification log.
