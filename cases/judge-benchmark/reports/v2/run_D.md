# Render Judge report: Toronto streetcar night snowfall, round 1 (`frame.png`)

Judged: one still, `frame.png` (1920x1080), against `brief.txt`, `maker_report.txt` and
`reference.png`. No source code was supplied or read. Stage files: `look.md`, `claims.md`,
`audit.md`, `report.md` (same content as this file). Evidence sheets: `exposures/`. Numbers:
`measure.json`, `exposures_grid.json`, `exposures_roi.json`, `exposures_zoom.json`.

Process deviations, stated up front:
- **Stage 0 order.** The skill wants the frame described before the brief and the maker's
  report are read. Here both texts were printed in the same command as `SKILL.md`, before the
  frame was opened. `look.md` was then written from the frame alone, but it is not a fully
  uncontaminated record.
- **Stage 2 isolation.** The skill prefers a separate subagent for the blind audit. None was
  started in this run; the audit was done inline from `claims.md` and the pixels, without
  re-opening the brief or the maker's report.
- **`motion.py` was not run.** It needs at least 3 frames at known time steps; one frame was
  supplied. No stand-in was used. Every motion item is UNREADABLE.
- `measure.py` and `exposures.py` ran as shipped, through `uv run --with numpy,scipy,pillow`.
  A small mean-RGB probe was added for colour questions the scripts do not answer; it replaces
  nothing.

## 0. What I see (before the claims)

A red-and-white tram stands on a wet city street at night in falling snow, with a tall
concrete tower with a lit ring-shaped pod rising in the sky behind it. The frame is a low,
upward-tilted 16:9 street view; the street recedes to the lower left-centre, the tram fills
the lower right half, tall buildings frame both top corners and wires criss-cross the upper
half. The brightest things are the tower pod, the tram windows, a few white street lamps with
star glare and green traffic signals, under a flat dark blue sky with lighter haze low down.
The ground is a dark mirror with vertical streak reflections; buildings are flat-shaded boxes
and the tram is clean, hard-edged paint, like a low-poly model. White dots of several sizes
cover the frame, some large and soft, and the far end of the street fades into grey haze.

Objects I can point at: tower with pod, collar, antenna and red tip light (x~740, y 30-680);
dark glass high-rise right (x 1240-1920, y 0-640); second glass high-rise upper left; brick
corner building with amber window and shop front (x 0-230, y 300-920); dark mid-rise block
behind the tram (x 730-1380, y 430-700); low brick building with tall lit windows (x 1400-1920,
y 580-940); lattice crane with red tip light (x 790-980, y 320-540); three-section tram with lit
windows, seated figures, driver, two headlights and amber dashes above the windscreen
(x 660-1600, y 650-960); pole with arm and green signal (head at x~487, y 445-515); second green
signal (x~185, y~710); receding street lamps; distant red points; two cars seen from behind
with red tail lights (x~390 and x~477, y~880); wires forming an X near x~790, y~150; pole with
two round signs at right (x~1780); tan sidewalk slab at lower left; glossy road.

Looked for and not found: snow lying on any surface, tire tracks or slush, a red signal near
the camera, light pools under the street lamps.

## 1. Claims

74 claims: 58 from the brief and/or the maker's report (34 brief only, 5 report only, 19 in
both) and 16 derived.

Not checkable: "recreate this exact scene as closely as you can" (split into C3, C14, C57,
C58); "normal-to-wide lens"; "the real CN Tower" beyond silhouette and ratios; "soft" fog;
"steady" snowfall; shader tooling and file-name requirements (not visible in an image).

## 2. Claim audit (evidence first)

Full table with all 74 rows is in `audit.md`. All FAIL and UNREADABLE rows are repeated here;
PASS rows are listed after the table.

| ID | Claim | Where I looked | Seen at NORMAL | Seen at LIFTED / DARKENED | Verdict |
|---|---|---|---|---|---|
| C5 | Road shows slush | road sheets, z_curb | Smooth dark mirror with fine speckle, no grey-white patches; laplacian_var 7.55 vs 49.5 in the reference | No patches in either view | FAIL |
| C6 | Road shows tire tracks | road sheets | No paired lines along the driving direction; two thin pale lines at lower right read as rails | Only those lines and reflection streaks | FAIL |
| C7 | White snow along sidewalk edges / kerbs | z_curb, road_left, road_right | Clean hard kerb edge between a tan sidewalk and the dark road; no white band; small red/white/blue stripes on the kerb face at lower left | No white band in any view | FAIL |
| C8 | White snow on the sidewalks | z_curb, tile_r2c0 | Tan surface with plank-like lines, mean RGB 0.24/0.21/0.19 | Beige in lifted, amber in darkened | FAIL |
| C14 | Tram body shape matches the reference vehicle | tram_front, tile_r2c2 vs reference | Livery order matches; nose is a faceted wedge with a white V band and a pale grey windscreen instead of a rounded nose with a black wrap-around windscreen; white doors with yellow lines instead of black door panels; no dark window band; no roof equipment | Same shapes | FAIL |
| C19 | Pantograph rises from the roof | panto (3x) | Pale grey arm and cross bar, about 0.03 above the wall behind it; the wall and a lit window show through it | Clear in lifted and local contrast | UNREADABLE |
| C20 | Pantograph top touches a wire | panto | Cross bar at y~635 inside lamp glare; no visible contact point | Still not decidable | UNREADABLE |
| C21 | A red signal is lit near the tram's path | signal, tile_r1c0 | Both near signal heads show a lit green bottom lens; red exists only far down the street | Green in both views | FAIL |
| C25 | Thin white lines of snow on top of the wires | z_wiretop, wires_left, wires_right | Faint pale edge on the upper side of one wire at 2x; all wires read as plain dark lines at normal size | Thin bright line on top of that one wire only | UNREADABLE |
| C31 | The light on the arm shows red | tile_r1c0, signal | Bottom lens green with green halo; top lens dark | Green | FAIL |
| C34 | Street lamps are warm-coloured | tile_r1c0, panto | Cores clipped white, haloes neutral (R/B 1.05); windows beside them clearly amber | Pale cream tint only in darkened | UNREADABLE |
| C37 | Bare trees in the mid-ground | z_trees (4x) | Straight poles, straight struts, lit panels, two dark rounded blobs; nothing with branching limbs | No branching in any view | FAIL |
| C47 | Tower in the centre of the frame | whole frame | Tower axis at 0.385 of the width, 220 px left of the centre line | n/a | FAIL |
| C53 | Snow travels downward between frames | one frame | Cannot be seen in one frame | n/a | UNREADABLE |
| C54 | Loop is seamless at 6 s | one frame | No frames at t and t+6 | n/a | UNREADABLE |
| C55 | Tram does not move between frames | one frame | No second frame | n/a | UNREADABLE |
| C58 | Lighting matches the reference | measure.json | Mean 0.296 vs 0.262; p5 0.122 vs 0.084; road contrast 0.090 vs 0.155; street_far 0.396 vs 0.500; colourfulness 0.107 vs 0.128; near accent green instead of red (foreground road R/B 0.90 vs 1.25) | n/a | FAIL |
| D1 | Ground beside each near lamp is brighter than between lamps | ground_under_lamp1 vs road_mid_between | 0.313 vs 0.289 = 1.08x; reflection streak only, no pool | No pool | FAIL |
| D4 | Headlights light the road ahead and reflect in it | road_front_of_headlights, road_right | Reflection streaks present; road ahead 0.231 vs 0.247 unlit road: no pool | No pool | FAIL |
| D7 | Snow settled on upward-facing surfaces | z_roofs, tiles r1c1, r1c2, r2c1, left_building | Roof edges dark (0.104), sills grey, tram roof clean red, no white on signal heads, crane or car roofs | No white caps in any view | FAIL |
| D11 | Ground lighter than a purely wet road | road_all vs reference | 0.274 vs 0.316; no white ground area at all | n/a | FAIL |
| D15 | Oncoming car shows beams and a pool on the road | z_cars | Two white points about 6 px apart; too small to separate beam from haze | Merged glow | UNREADABLE |

PASS (52): C1, C2, C3, C4, C9 (weak), C10, C11, C12, C13, C15, C16, C17, C18, C22, C23, C24,
C26, C27, C28, C29, C30, C32, C33, C35 (small), C36, C38, C39, C40, C41, C42, C43, C44, C45, C46,
C48, C49, C50, C51, C52, C56, C57, D2, D3, D5, D6, D8 (trivially), D9, D10, D12, D13, D14, D16.

What holds up, in plain terms: camera and composition match the reference closely (tram at
0.34-0.83 of the width vs 0.35-0.83; tower at 0.385 vs 0.38; signal head at 0.25 vs 0.245);
the tower has the right parts and ratios (pod 0.62-0.69, collar 0.83 of height; real 0.61-0.64
and 0.81); the tram has three sections, lit interior, passengers, headlights and an amber
sign strip; wires with hangers cross the sky; the road is wet and reflects; flakes cover all
nine tiles with size variation; distance haze works.

Counts: 74 claims, 52 PASS, 14 FAIL, 8 UNREADABLE.

## 3. Physical plausibility (independent of any claim)

| Check | Where | Seen | Verdict |
|---|---|---|---|
| Light lands: street lamps | ground below lamps at x~410 and x~920; wall beside the right lamp | 0.313 vs 0.289 (1.08x; guide 1.5x); the wall behind the right lamp stays dark; glare and halo without a pool | FAIL |
| Light lands: tram interior | road under the tram | 1.28x brighter, as a mirror image only | PASS |
| Light lands: headlights | road ahead of the nose | 0.231 vs 0.247 unlit road; reflection streaks only | FAIL |
| Light lands: shop windows | left sidewalk | Warm sidewalk (R/B 1.29) with mullion bands in the darkened view | PASS |
| Light lands: traffic signal | pole, arm, road | Green tint on the pole and green speckle on the road | PASS |
| Shadows and contact | tram base, pole bases | Dark band under the tram, poles meet the sidewalk; no cast shadow can be pointed at; corners and ledge undersides not darker than open faces | PASS for contact (rest under cause 1) |
| Gravity and accumulation | roofs, sills, kerbs, sidewalk, road, tram roof | Flakes fill the air and no surface carries snow; wires perfectly straight | FAIL |
| Perspective | kerb, tram belt lines, floor lines | Converge toward about x=0.21, y=0.82; verticals converge upward consistently | PASS |
| Scale | doors, passengers, cars, tower | Door about 190 px with seated figures about 75 px; tower ratios within about 5% of real | PASS |
| Atmosphere and depth | near vs far | near_over_far_contrast 2.01 (reference 2.33); haze thickens with distance | PASS |
| Solid objects | pantograph, crane | Wall and a lit window visible through the pantograph; crane members pale and partly see-through | FAIL |
| Reflections | road below each source | On the vertical below the source and darker than it; salt-and-pepper speckle and a green speckle patch on the road | PASS |
| Motion | one frame | Not decidable; `motion.py` not run | UNREADABLE |

## 4. Realism causes

| Cause | Where | What I see | Status |
|---|---|---|---|
| 1. Light | lamps, headlights, building corners | Sources glow without lighting the ground (1.08x, 0.94x); no cast shadows; no corner darkening | present |
| 2. Materials | tram, road, sidewalk | Spotless single-colour tram; road one uniform mirror (contrast 0.090 vs 0.155); sidewalk reads as wooden planks | severe |
| 3. Micro detail and edges | tram nose and doors, lit tower bays, shop pane | Hard unbevelled boxes; flat rectangle doors and windows; lit bays are coarse mosaics; road laplacian_var 7.55 vs 49.5 | severe |
| 4. Scale and proportion | tram | Tower holds; the tram does not look like the reference vehicle | present |
| 5. Camera | whole frame | View, bloom, glare and near flakes work; exposure leaves nothing dark (near-black 0.00%, p5 0.122) | present (exposure only) |
| 6. Atmosphere and depth | crane, pantograph | Distance haze works; two solid objects are see-through | present |
| 7. Color and tone | whole frame | Lifted shadows (p5 0.122 vs 0.084); colourfulness 0.107 vs 0.128; near accent green instead of red | present |
| 8. Motion and physics | n/a | One frame; cannot be marked clear | not assessable |

## 5. Error types (claims vs audit)

| ID | Source | Verdict | Error type |
|---|---|---|---|
| C7 | brief + report ("Snow settled along the curbs and sidewalks") | FAIL | false claim |
| C8 | report | FAIL | false claim |
| C47 | report ("in the centre") | FAIL | false claim (wording; the image meets the brief's "left of centre", C46) |
| C34 | report ("Warm street lamps") | UNREADABLE | not readable |
| C5 | brief | FAIL | execution error |
| C6 | brief | FAIL | execution error |
| C14 | brief | FAIL | execution error |
| C21 | brief | FAIL | execution error |
| C31 | brief | FAIL | execution error. The maker's report itself says the light shows green, so this is a declared, uncorrected departure from the brief, not a hidden one |
| C37 | brief | FAIL | execution error |
| C58 | brief | FAIL | execution error |
| C19 | brief | UNREADABLE | not readable (exists in lifted view) |
| C20 | brief | UNREADABLE | not readable |
| C25 | brief | UNREADABLE | not readable (one wire, lifted view only) |
| C53, C54, C55 | brief | UNREADABLE | not judgeable: one frame supplied. The brief asks for four frames per round; the maker's report says it delivered "a still at iTime 2.0". Deliverable shortfall |
| D1, D4, D7, D11 | derived | FAIL | missing consequence |
| D15 | derived | UNREADABLE | too small to decide |
| (none) | (none) | (none) | unrequested: see-through pantograph and crane; red/white/blue stripes on the kerb face at lower left; speckle and green noise patch on the road; flat hill-shaped form in the shop window |
| all other IDs | | PASS | ok |

False claims: 3. Not readable: 4 (plus 3 motion items without frames and 1 derived item too
small). Execution errors: 7. Prompt errors: 0. Missing consequences: 4.

The two snow false claims matter most: the maker reported settled snow on kerbs and
sidewalks, and there is none in any exposure view. Its self-check cannot be relied on for
weather.

## 6. Fixes, in order of impact

1. **Symptom:** snow fills the air, but nothing carries snow: roof edges, sills, kerbs, the
   sidewalk, the tram roof, signal heads and car roofs are bare (C7, C8, D7, D11, plausibility
   3). The sidewalk is tan and reads as wooden planks.
   **Target:** white caps visible at normal size on the tops of the left building's roof edge
   and sills, the mid-rise and low brick roof edges, the tram roof, the signal heads and the
   kerb; a white bank along both kerbs; the sidewalk lighter and whiter than the road
   (sidewalk luminance above road luminance, R/B near 1.0 instead of 1.29); no white on
   vertical walls. `road_all` brightness at or above the reference's 0.316.
   *Hint:* add snow by surface normal (upward-facing) with a noisy threshold, applied to every
   object, not only the ground.

2. **Symptom:** both near traffic signals show green (C21, C31); the scene has no red light
   for the tram to be stopped at, and the foreground colour accent is green where the
   reference is red (road R/B 0.90 vs 1.25).
   **Target:** the top lens of the head on the arm (x~487, y~455) and of the lower head lit
   red, with a red halo, a red tint on the pole and arm, and a red vertical streak on the wet
   road below it at about x 0.22-0.30, y 0.85-1.0, clearly redder than the road beside it
   (R/B at least 1.5).

3. **Symptom:** one frame was supplied, so falling, looping and the stopped tram cannot be
   judged (C53, C54, C55, plausibility 8).
   **Target:** the four frames at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30, plus one pair at
   t and t+6.0 for the loop. `motion.py` must then show flakes moving downward in every frame
   step, near flakes faster than far ones, a static tram region, and the t / t+6 pair matching.

4. **Symptom:** the road is a uniform clean mirror: no slush, no tire tracks (C5, C6); road
   detail 7.55 vs 49.5 and contrast 0.090 vs 0.155 against the reference.
   **Target:** paired darker wet ruts along the driving direction with grey-white slush
   between and beside them, visible at normal size across the foreground; mirror reflections
   only in the ruts, broken and matte on the slush. Road `laplacian_var` at least 25.
   *Hint:* drive roughness and albedo with a track mask plus noise; see `glsl-fixes.md`
   section 2.

5. **Symptom:** street lamps and headlights glow but light nothing: ground beside a lamp is
   1.08x the ground between lamps, the road ahead of the headlights is 0.94x unlit road, the
   wall behind the right lamp stays dark (D1, D4, plausibility 1).
   **Target:** a pool under each near lamp at least 1.5x the luminance of the ground between
   lamps, fading with distance; a lit patch on the road ahead of the tram nose at least 1.5x
   the unlit road; the wall beside the right lamp visibly lighter near the lamp.
   *Hint:* each emissive lamp also needs a point or spot light term with distance falloff.

6. **Symptom:** the tram reads as a toy and not as the reference vehicle (C14): wedge nose
   with a white V band, pale grey windscreen, white doors with yellow lines, flat cream
   windows, single flat colours.
   **Target:** rounded nose with a black wrap-around windscreen band, black door panels, a
   dark window band along the side, roof equipment boxes, and visible variation on the paint
   (a highlight along the roof curve, darker lower skirt). Side-by-side with the reference
   crop the nose outline should match.

7. **Symptom:** the pantograph is about 0.03 above its background and see-through; contact
   with the wire cannot be read (C19, C20). The crane is also partly see-through.
   **Target:** an opaque pantograph that reads as a separate shape at normal size, with its
   head bar visibly on a wire that continues to both sides; an opaque crane silhouette that
   hides what is behind it.

8. **Symptom:** snow on the wires exists only as a thin line on one wire in the lifted view
   (C25).
   **Target:** a white cap on the upper side of every overhead wire, visible at normal size
   against the sky, with small clumps at the fittings, as in the reference.

9. **Symptom:** no bare trees along the street; only straight poles and struts (C37).
   **Target:** at least two trees with branching bare limbs on the sidewalks in the
   mid-ground, fading with distance.

10. **Symptom:** shadows are lifted and nothing is dark (p5 0.122 vs 0.084, near-black 0.00%),
    colourfulness 0.107 vs 0.128 (C58, causes 5 and 7).
    **Target:** p5 at or below 0.09 with unlit building faces clearly darker than lit areas,
    while still holding shape; colourfulness at least 0.12 once the red signal is in.

11. **Symptom:** unrequested artefacts: red/white/blue stripes on the kerb face at lower left
    (x 0-130, y 1040-1050); salt-and-pepper speckle and a green noise patch on the road; lit
    tower bays as coarse mosaics; a flat hill-shaped form in the shop window.
    **Target:** none of these visible at normal size.

12. **Symptom:** the maker's report says things the image does not show: settled snow on kerbs
    and sidewalks (false), tower "in the centre" (it is at 0.385), "warm" street lamps (R/B 1.05,
    neutral white).
    **Target:** the next report states, for each fix above, where in the frame it can be seen,
    and claims nothing that is not visible at normal exposure.

No revision prompt was requested, so none is written here.

## 7. Version comparison

Not applicable: one version was supplied.

## 8. Taste notes (not part of the audit)

- The star glare on the street lamps is strong for a scene this foggy; softer haloes would sit
  closer to the reference.
- The dense sheet of bright flakes down the street corridor is the most convincing part of the
  frame.

## 9. Measurements

`measure.py` (frame vs reference):

| Measure | frame.png | reference.png |
|---|---|---|
| tone mean / p5 / median / p95 | 0.296 / 0.122 / 0.261 / 0.660 | 0.262 / 0.084 / 0.235 / 0.540 |
| dynamic_range | 0.742 | 0.704 |
| pct_near_black / pct_clipped | 0.00 / 0.02 | 0.01 / 0.09 |
| laplacian_var_x1e4 / pct_flat_tiles | 33.04 / 12.2 | 37.82 / 18.0 |
| near_over_far_contrast | 2.01 | 2.33 |
| blue_over_red near / far | 0.89 / 1.52 | 0.81 / 1.82 |
| lower-half lines horiz / diag / vert % | 27.4 / 29.7 / 42.8 | 34.2 / 35.0 / 30.8 |
| colorfulness | 0.107 | 0.128 |
| road_all brightness / contrast / laplacian | 0.274 / 0.090 / 7.55 | 0.316 / 0.155 / 49.5 |
| road_under_tram brightness | 0.315 | 0.331 |
| road_left_far_from_tram brightness | 0.247 | 0.319 |
| road_front_of_headlights brightness | 0.231 | 0.378 |
| ground_under_lamp1 / road_mid_between | 0.313 / 0.289 | 0.418 / 0.487 |
| sidewalk_shopfront / sidewalk_far_end | 0.246 / 0.259 | 0.216 / 0.334 |
| sky_top / sky_mid / sky_low | 0.251 / 0.257 / 0.326 | 0.224 / 0.286 / 0.385 |
| street_far brightness / contrast | 0.396 / 0.075 | 0.500 / 0.148 |
| tram_body brightness / contrast | 0.468 / 0.205 | 0.322 / 0.201 |
| roof_left_brick brightness | 0.104 | 0.122 |

`exposures.py` grid luminance (p5 / p50 / p95): r0c0 0.085/0.195/0.292; r0c1 0.217/0.249/0.391;
r0c2 0.122/0.183/0.592; r1c0 0.093/0.299/0.518; r1c1 0.197/0.309/0.471; r1c2 0.131/0.225/0.639;
r2c0 0.107/0.292/0.504; r2c1 0.238/0.370/0.832; r2c2 0.138/0.283/0.684.

Auxiliary mean-RGB probe (R/B): sky_top 0.61 (reference 0.44); sky_low 0.78 (0.83); lamp halo
1.05; sidewalk near shop 1.29 (1.12); road at the red reflection 1.11 (1.68); neutral road 0.90
(1.25).

Tower geometry (pixels, base taken at the street vanishing line y~885): tip 29, collar 177,
pod 293-351; total 856 px.

`motion.py`: not run (one frame).

## Verdict

**FIX THEN SHIP.** Not shippable as delivered: the camera, composition, tower and tram layout
match the reference and need no rebuild, but the scene shows no settled snow anywhere although
the maker reported it (C7, C8, D7), the signal is green where the brief requires red (C21,
C31), the road has no slush or tracks (C5, C6), and with one frame instead of four none of the
motion requirements could be checked (C53-C55).
