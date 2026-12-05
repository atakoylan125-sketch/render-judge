# Render Judge report: Toronto streetcar night snowfall, round 1 (frame.png)

Judged: `frame.png` (1920 x 1080, one still) against `brief.txt`, `maker_report.txt` and `reference.png`. Stage files: `look.md`, `claims.md`, `audit.md`, this report. Evidence sheets: `exposures/`. Numbers: `measure.json`.

Process notes:
- Stages ran in order 0, 1, 2, 3, each written before the next began. Stage 2 ran in the same agent as Stage 1 (no subagent was started); the brief and the maker's report were not re-opened during it.
- Scripts: `measure.py` and `exposures.py` ran unmodified through `uv run --with numpy,scipy,pillow python3` (system Python has no numpy). `motion.py` could not be run: it needs at least 3 frames and only one was supplied. No script was replaced by a stand-in. One supplementary pixel read (mean RGB of 8 small boxes) backs the colour statements in C27, C42, C43.
- No source code was available or read; all hints below are generic.
- The skill names the Stage 3 file `report.md`; the tool environment refused a file of that name, so Stage 3 exists only as this file, `judge_report.md`.

## 0. What I see (before reading the brief or the maker's report)

A red and white articulated low-floor tram with lit windows and passenger silhouettes stands on a city street at night, with a tall concrete observation tower of CN Tower shape behind it. It is a wide 16:9 street-level shot from a low camera on the left of the road; the tram sits in the lower right half, the tower slightly left of centre, tall buildings frame both edges and the street recedes to lower left of centre. Light comes from white street lamps with bloom, two green traffic signals, warm windows, the tram's interior and headlights, and small red tail lights far down the street, under a dark blue sky. Materials are red brick, dark blue gridded glass, a glossy flat-coloured tram, dark wet asphalt with reflections and white snow; surfaces are clean and low in fine detail. Snow falls across the whole frame as small specks and large soft flakes, the far street fades into grey-blue haze, and snow lies on the road, the curb and the tops of the wires.

Objects I can point at: tram with driver, passengers, amber sign, headlights (lower right, x 35-83%, y 60-90%); tower with pod, antenna, red tip light (x 36-42%, y 2-62%); glass high-rise right (x 64-100%, y 0-60%); dark high-rise upper left; brick corner building with lit shopfront left (x 0-12%); brick mid-rises behind the tram; low brick building behind the tram nose; mast-arm signal lit green (x 25%, y 46%) and a second green head on the pole (x 9.5%, y 66%); receding street lamps left and one lamp above the tram; overhead wires with white tops; utility pole right with two red-ring signs; two cars with red tail lights far down the street; bare trees on the left sidewalk; wet road with rails and snow patches; snow-topped curb left; a faint pantograph-like frame on the tram roof (x 43-47%, y 58-66%). Not seen at this stage: any crane, any red signal, any oncoming headlights.

## 1. Claims

68 claims: 33 from the brief only, 3 from the maker's report only (C25, C27, C51), 15 in both, 17 derived.

Not checkable from pixels: "as closely as you can", "modern", "real", "steady", "soft" (folded into C11, C32, C41, C44, C49, C50); shader format, skill workflow, bundling and file names (out of scope for a pixel audit).

Deliverable gap noted, not graded as a visual claim: the brief asks for four frames at 1/30 s steps; the maker's report says one still was delivered, and one still is what was supplied here. Every motion claim is therefore unsettled.

## 2. Claim audit (evidence first)

The full table with all 68 rows is in `audit.md`. Passing rows are summarised; every FAIL and UNREADABLE row is given in full.

Passing (54): C1 16:9; C2 street-level camera; C3 upward tilt; C4 wet asphalt; C5 tire lanes; C6 curb snow; C8-C13 streetcar present, red and white, three sections, low-floor, lit interior, passenger silhouettes; C14 headlights; C15 destination sign (amber blocks, no legible text); C16 pantograph (low contrast); C18 diagonal wires; C19 hangers; C20 snow caps on wires; C21-C23 brick corner building, warm windows and shopfront, pole with mast arm and signal; C25 signal shows green; C26 receding lamps; C27 lamps warm (borderline, R/B 1.06, reads near-white); C28 vanishing point left-centre; C30 distant red lights; C31 bare trees; C32 far haze; C33-C36 glass tower, balconies, irregular lit windows, low brick building; C38-C41 tower left of centre, tallest, pod lit, height ratios 66% / 83% / 17% against 62% / 81% / 17% real and 65% / 83% measured in the reference; C42-C43 deep blue sky, lighter and less blue at the horizon; C44 snow in all nine tiles; C49 composition matches the reference (tram x 0.345-0.835 vs 0.35-0.83, tower axis 0.385 vs 0.38, pod y 0.30 vs 0.30); C51 reflections on wet asphalt; D2, D3, D6-D13, D15-D17.

| ID | Claim | Where I looked | Seen at NORMAL | Seen at LIFTED / DARKENED | Verdict |
|---|---|---|---|---|---|
| C24 | The traffic light on the arm shows red | x 0.24-0.26, y 0.42-0.50 | Lowest lamp lit green with a green halo, top and middle lamps dark; box mean RGB 0.58/0.86/0.74 | LIFTED: larger green halo. DARKENED: green core only | FAIL |
| C45 | Snow settled on roofs, ledges, streetcar roof, sills, not on walls | roofs at x 0.48-0.70, y 0.40-0.46 and x 0.72-1.0, y 0.53-0.60; tram roof | White on wires, curb, sills, balcony edges; walls clean. Low brick roof edge dark grey, mid-rise parapet bare, tram roof a thin pale line only | LIFTED (`exposures/right_lowbrick_roof.png`): roof edge stays grey-brown. DARKENED: nothing | FAIL |
| C50 | Lighting matches the reference: exposure and dominant accent | whole frame vs reference | Mean 0.329 vs 0.262, p95 0.727 vs 0.546; foreground ground 0.706 vs 0.197; road beside tram 0.571 vs 0.418; accent green where the reference is red; colourfulness 0.103 vs 0.128 | Hue and ratios unchanged | FAIL |
| D1 | Ground beside the lit streetcar windows is brighter than ground away from it | snow strip beside the tram | 0.47 directly under the body, 0.595 just beyond, 0.706 in the foreground away from the tram; no patch that follows the windows | DARKENED (`exposures/tile_r2c1.png`): strip evenly lit | FAIL |
| D4 | Ground under each street lamp brighter than between lamps | left curb, road, foreground snow | 0.516 under the nearest lamp, 0.47 further on, 0.706 in the foreground with no lamp above it; no pool, no falloff | DARKENED (`exposures/tile_r2c0.png`): one even bright sheet | FAIL |
| D14 | No wire ends in mid-air | wire ends | A wire from the left edge at y 0.19 stops in open sky at x 0.335, y 0.245 | All panels of `exposures/wire_end.png`: clean stub, nothing continues | FAIL |
| C7 | Red traffic-light glow reflected on the wet road | x 0.15-0.5, y 0.85-1.0 | No red streak; faint magenta-grey tint at x 0.28-0.36, y 0.90-0.95 | LIFTED (`exposures/red_reflection.png`): red-magenta smear next to a green one. DARKENED: nothing | UNREADABLE (LIFTED only) |
| C17 | Pantograph head touches an overhead wire | x 0.42-0.52, y 0.56-0.62 | Head bar and nearest wire are blurred grey strokes inside the lamp bloom; meeting point not separable | LIFTED / LOCAL CONTRAST (`exposures/panto_head.png`): strokes overlap at the bar's left end, still not a resolvable contact | UNREADABLE (too small, washed by haze) |
| C29 | Distant car headlights facing the camera | x 0.17-0.33, y 0.74-0.84 | Two cars seen from behind with red tail lights; one white dot about 6 px wide between them at x 0.227, y 0.815 | LIFTED: small halo, still single. DARKENED: single dot | UNREADABLE (too small to tell from a lamp) |
| C37 | Construction crane right of the tower | x 0.40-0.66, y 0.25-0.62 | Sky with flakes; at most a barely darker smudge at x 0.44-0.49, y 0.30-0.45 | LIFTED (`exposures/crane_tight.png`): lattice mast at x 0.43-0.44, y 0.43-0.50 and a jib rising to a small box near x 0.495, y 0.30, a few levels darker than the sky. DARKENED: nothing | UNREADABLE (LIFTED only) |
| C46 | Snow moves downward continuously in real time | frame sequence | One frame | n/a | UNREADABLE (needs 3+ frames) |
| C47 | Seamless 6 s loop | frame sequence | One frame | n/a | UNREADABLE (needs frames at t and t + 6 s) |
| C48 | Streetcar stays still between frames | frame sequence | One frame | n/a | UNREADABLE (needs 3+ frames) |
| D5 | Green signal tints nearby surfaces or the wet road | pole, road x 0.2-0.4 | Green halo in the air around both heads; faint green stipple on the road at x 0.20-0.26, y 0.92 | LIFTED: green patch on road and wet sidewalk becomes clear | UNREADABLE (ground tint LIFTED only) |

Counts: 68 claims, 54 PASS, 6 FAIL, 8 UNREADABLE.

Anti-leniency pass: C45 downgraded from PASS to FAIL (the claim names roofs; roofs are visible and bare). C29 downgraded from PASS to UNREADABLE (Stage 0 saw only tail lights). C16, C27, C41 kept with stated limits.

## 3. Physical plausibility (independent of any claim)

| Check | Where | Seen | Verdict |
|---|---|---|---|
| Light lands on surfaces: street lamps | ground under and between lamps | Even bright snow, 0.516 / 0.47 / 0.706, no pools or falloff | FAIL |
| Light lands: tram interior | snow strip beside the tram | No gain toward the tram | FAIL |
| Light lands: tram headlights | snow ahead of the nose | Bright wedge, p95 0.855, survives DARKENED | PASS |
| Light lands: shop windows | wet sidewalk | Warm brown with an orange streak in DARKENED | PASS |
| Light lands: green signals | pole, road | Glow in the air; ground tint only in LIFTED | UNREADABLE |
| Light lands: lamp above the tram | wall behind it | 0.377 vs 0.223 (1.7x) but as a round bloom over wall, sky and wire alike | UNREADABLE |
| Shadows and contact | tram, poles, curb | Dark band under the tram, dark pole feet, shaded curb face; no cast shadows from poles or tram on the snow | PASS (contact) |
| Gravity and accumulation: wires, curb, sills, balcony edges | upper frame, curb, facades | White on upward faces only | PASS |
| Gravity and accumulation: roofs | low brick roof, mid-rise parapet, tram roof | Bare at every exposure while thin wires carry a clear cap | FAIL |
| Hanging things | wires | One wire stops in open sky at x 0.335, y 0.245 | FAIL |
| Perspective | curb, rails, lamps, tram, facades | Street lines meet near x 0.21, y 0.80; verticals converge upward | PASS |
| Scale | tram, cars, storeys, passengers, tower pod | Consistent overall; pod disc about 13% of tower height wide against about 10% in the reference; front passenger shape about 1.6x the middle ones where windows grow 1.3x | PASS, two minor mismatches |
| Atmosphere and depth | near vs far | near/far contrast 2.10 (reference 2.33); far street and tower greyed | PASS |
| Reflections | wet patches | Tram and lamp streaks sit under their sources; signal reflection not visible at normal exposure | PASS, signal reflection UNREADABLE |
| Motion | n/a | One frame; `motion.py` not run | UNREADABLE |

Also found, claimed by no one: coloured speckle noise inside the wet reflections (x 0.18-0.30, y 0.88-0.98 and x 0.35-0.55, y 0.93-1.0); several lower wires on the right are white through their whole thickness and read as glowing lines; a plain grey block under the tram nose with no bogie or wheel detail.

## 4. Realism causes

| Cause | Where | What I see | Status |
|---|---|---|---|
| 1. Light | ground snow left and centre | One even sheet at about 0.7, no lamp pools, no gain beside the tram, no cast shadows; bloom is a screen disc over wall, sky and wire alike | present |
| 2. Materials | tram, tower windows | Flat single-colour tram panels with no street reflection; tram windows flat white cards; lit tower panels flat cream rectangles with no interior | present |
| 3. Micro detail and edges | right tower top, reflections, tram | Coarse blocks in upper lit windows (x 0.73-0.76, y 0.04-0.10); speckle in reflections; no seams, wipers, mirrors or bogies on the tram | present |
| 4. Scale and proportion | tower pod, passengers | Pod too wide; front passenger oversized | present (minor) |
| 5. Camera | whole frame | Position, lens and tilt agree with the reference; bloom and soft near flakes present | clear |
| 6. Atmosphere and depth | far street, tower | Haze grows with distance | clear |
| 7. Color and tone | whole frame | 26% brighter than the reference, foreground ground 3.6x; green accent instead of red; colourfulness 0.103 vs 0.128 | present |
| 8. Motion and physics | n/a | Not markable from one frame; cannot be called clear | not assessable |

No cause is severe. The frame does not read as clay; it reads as a clean stylised render of the right scene with the wrong signal colour and an over-lit ground.

## 5. Error types (claims vs audit)

| ID | Source | Verdict | Error type |
|---|---|---|---|
| C24 signal shows red | brief (the report states green) | FAIL | execution error; the report declares the deviation instead of correcting it |
| C45 snow on roofs | brief | FAIL | execution error |
| C50 lighting matches reference | brief | FAIL | execution error |
| D1 tram light on the ground | derived | FAIL | missing consequence |
| D4 lamp pools on the ground | derived | FAIL | missing consequence |
| D14 wire ends in mid-air | derived | FAIL | missing consequence; also `unrequested` (a stub that hurts the image) |
| C37 crane | brief + report | UNREADABLE (LIFTED only) | not readable: technically there, visually absent |
| C29 distant headlights | brief + report | UNREADABLE | not readable |
| C7 red glow on the road | brief | UNREADABLE (LIFTED only) | execution error, tied to C24 |
| C17 pantograph touches wire | brief | UNREADABLE | execution error (not readable) |
| D5 green tint on ground | derived | UNREADABLE | missing consequence (not readable) |
| C46, C47, C48 motion, loop, tram still | brief | UNREADABLE | not settled: frames not delivered |
| speckle in reflections, white wires | none | plausibility note | unrequested |
| all other 54 | brief / report / derived | PASS | ok |

False claims: 0. Not readable: 2 (C37, C29). Execution errors: 3 FAIL (C24, C45, C50) plus 2 unreadable (C7, C17). Prompt errors: 0. Missing consequences: 3 FAIL (D1, D4, D14) plus 1 unreadable (D5). Unsettled for lack of frames: 3.

On the maker's report: 11 of its 13 items pass at normal exposure. Item 10 (crane) and item 12 (distant headlights) are worded as delivered but cannot be seen by a viewer. Item 5 reports a green signal without noting that the brief asks for red in three places. The report also confirms that only one still was delivered where four frames were required.

## 6. Fixes, in order of impact

1. **Symptom:** the signal on the mast arm (x 0.25, y 0.47) and the head on the pole (x 0.095, y 0.66) are lit green; the reference and the scene's logic (streetcar stopped at the light) call for red. **Target:** the top lamp of both heads lit red, lower lamps dark; the halo around them red; box mean at x 0.24-0.26, y 0.42-0.50 with R clearly above G and B.
2. **Symptom:** no red reflection on the wet road under the signal; only a faint smear at x 0.28-0.36, y 0.90-0.95 that appears in the lifted view. **Target:** a red vertical streak on the dark wet asphalt below the signal, visible at normal exposure without lifting, darker than the lamp itself, broken where snow covers the road. *Hint:* the reflection term exists (the tram's red body reflects); the signal emitter likely is not sampled by it, or is too weak once the glow is added in screen space.
3. **Symptom:** the ground snow is one even bright sheet (0.706 in the foreground, 0.516 under the nearest lamp, 0.47 further on) and the frame is 26% brighter than the reference (mean 0.329 vs 0.262; foreground ground 0.706 vs 0.197). **Target:** whole-frame mean luminance within about 10% of the reference; ground under each near lamp at least 1.5x the ground midway between lamps, fading with distance from the pole; foreground snow away from any lamp darker than snow under a lamp. *Hint:* snow albedo or ambient is too high; give each lamp a light term with distance falloff on the ground instead of only a glow in the air.
4. **Symptom:** the snow strip beside the lit tram shows no gain from the windows (0.47 to 0.595 beside the tram against 0.706 away from it). **Target:** a soft lighter band on the ground along the window side of the tram, brightest opposite the windows, at least 1.3x the same snow 5 m further out, with the contact band under the skirt kept dark.
5. **Symptom:** motion, loop and "streetcar stays stopped" cannot be judged; one still was delivered instead of four frames. **Target:** frames at iTime 2.0, 2.0 + 1/30, 2.0 + 2/30, 2.0 + 3/30, plus one at 8.0 for the loop check; flakes displaced downward frame to frame, near flakes moving further on screen than far ones, tram pixels unchanged, frame at 8.0 matching frame at 2.0.
6. **Symptom:** the crane right of the tower appears only in the lifted view (mast x 0.43-0.44, y 0.43-0.50; jib to x 0.495, y 0.30), a few levels darker than the sky. **Target:** the crane reads at normal size as a separate silhouette against the sky, with mast, jib and at least one warning light, standing behind the mid-rise roofline as in the reference (reference: x 0.41-0.47, y 0.32-0.55).
7. **Symptom:** roofs carry no snow (low brick building edge at x 0.72-1.0, y 0.53-0.60; mid-rise parapet at x 0.48-0.70, y 0.40-0.46; tram roof) while wires a few centimetres wide carry clear white caps. **Target:** a white band along the top edge of each visible roof and a light dusting on the tram roof, none on vertical walls.
8. **Symptom:** one overhead wire stops in open sky at x 0.335, y 0.245. **Target:** every wire runs to a pole, a building, another wire or the frame edge; no free ends.
9. **Symptom:** the far end of the street shows two cars from behind and one 6 px white dot; no oncoming headlights can be identified. **Target:** at least one pair of white headlights facing the camera at x 0.19-0.25, y 0.80-0.83, with glare larger than the tail lights and a short pale reflection on the road below.
10. **Symptom:** the pantograph head and the wire above the roof (x 0.43-0.47, y 0.58-0.60) dissolve into the lamp bloom, so contact cannot be seen. **Target:** a dark pantograph arm and head bar distinct from the wall behind, with one wire line resting on the head bar.
11. **Symptom:** coloured speckle inside the wet reflections (x 0.18-0.30, y 0.88-0.98; x 0.35-0.55, y 0.93-1.0). **Target:** reflections smooth or streaked, with no pixel-scale colour noise in the lifted view. *Hint:* a per-pixel random roughness or jittered reflection ray without filtering.
12. **Symptom:** the lower wires at right (x 0.60-1.0, y 0.28-0.50) are white through their full thickness. **Target:** a dark wire with a thin white cap on top, as on the two upper diagonals.
13. **Symptom (minor):** tower pod disc is about 13% of tower height wide against about 10% in the reference; the front passenger shape is about 1.6x the others. **Target:** pod width within 10% of the reference ratio; passenger shapes scaling with their windows.

## 7. Version comparison

Not applicable: one version was supplied.

## 8. Taste notes (not part of the audit)

- The tram reads as a paper model: flat panels, white card windows, bowling-pin passengers. Seat rows, handrails and a little reflection of the street in the body would help more than extra geometry.
- The destination sign is five amber blocks; even an unreadable dot-matrix texture would read better.
- The bloom stars on the lamps are a good match for the reference.

## 9. Measurements

| Measure | frame.png | reference.png |
|---|---|---|
| Mean luminance | 0.329 | 0.262 |
| p5 / median / p95 | 0.124 / 0.276 / 0.727 | 0.084 / 0.235 / 0.546 |
| Dynamic range (p99 - p1) | 0.754 | 0.704 |
| Clipped / near black | 0.02% / 0.00% | 0.09% / 0.01% |
| Flat tiles | 11.5% | 18.0% |
| Near/far contrast | 2.10 | 2.33 |
| Blue over red, near / far | 0.91 / 1.52 | 0.81 / 1.82 |
| Colourfulness | 0.103 | 0.128 |
| Lower-half edges H / D / V | 48.2 / 29.2 / 22.6% | 34.2 / 35.0 / 30.8% |
| Foreground ground (x 0.08-0.16, y 0.93-1.0) | 0.706 | 0.197 |
| Road beside tram | 0.571 | 0.418 |
| Road ahead of tram | 0.525 | 0.359 |
| Wet patch (x 0.20-0.30, y 0.90-0.96) | 0.274 | 0.345 |
| Far street brightness / contrast | 0.397 / 0.074 | 0.503 / 0.150 |
| Signal box mean | 0.593 (RGB 0.58/0.86/0.74) | 0.360 |
| Lamp core RGB | 0.806/0.791/0.762 | n/a |
| Sky top / above roofs RGB | 0.21/0.25/0.35 / 0.29/0.33/0.38 | n/a |

Region luminance from `exposures.py`: crane_tight p5/p50/p95 0.261/0.301/0.362 (the crane sits inside that 0.10 spread); tower_pod p95 0.838; road_front p95 0.855; left_building p5 0.068.

## Verdict

FIX THEN SHIP. The composition, tower, streetcar, wires and weather match the reference and 54 of 68 claims hold, but the signal is green where the brief asks for red in three places, the ground is over-lit with no light landing from lamps or tram, the crane and the oncoming headlights cannot be seen, and none of the motion requirements can be confirmed from the single frame delivered.
