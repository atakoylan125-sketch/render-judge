# Render Judge report: Toronto streetcar, snowy night, round 1 (frame.png)

**Verdict:** FIX THEN SHIP. The composition, camera and inventory match the reference closely, but the traffic light is green where the brief requires red (so the red road glow is missing too), three of the four required frames were not delivered so no motion or loop can be verified, and the streetcar and buildings read as flat-shaded models.

Limits of this judgement, stated up front:
- Only one frame exists in the folder. Every motion, timing and loop rule is `not checkable`.
- `scene.glsl` is not in the folder, so fixes name techniques and scene parts, not lines.
- `scripts/measure.py` could not run: no Python on this machine has numpy, scipy or pillow, and I did not install anything. The numbers below come from a pure-Python stand-in that uses the same formulas for tone, tile flatness, depth and region brightness/contrast (resize by ffmpeg to 960 wide). Laplacian variance, edge sharpness and line-direction shares were not computed. `scripts/motion.py` was not run (one frame, same missing modules).
- I read the brief and the maker's report before writing the five sentences below, because the task handed them over together. The sentences describe only what the pixels show.

## What I see (before reading the maker's report)
1. Subject: a red and white three-section streetcar stands on the right half of a snowy city street at night, with a tall concrete tower with a lit ring-shaped pod rising left of centre behind it.
2. Framing: street-level camera at a corner, wide lens, tilted slightly up, the street vanishing at lower left; a dark glass high-rise fills the upper right and a dark brick corner building the left edge.
3. Light: cool white street lamps with star-shaped glare, warm lit windows, a bright white tram interior, and two green traffic lights on the left; the sky is a flat deep blue.
4. Materials: surfaces are flat-coloured and hard-edged, the tram body is uniform grey-white and red with almost no shading, the road is a dark mirror with snow patches and noisy sparkle.
5. Atmosphere: round and slightly stretched white flakes cover the whole frame at a few sizes, and the far end of the street fades into pale blue-grey haze.

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Traffic light on the arm (left, x 0.25, y 0.45) | Its colour spills onto the road below and reflects as a vertical streak | present, wrong colour | Faint green patch on the road at lower left (x 0.23, y 0.91), mean RGB 58,63,67 against 45,47,55 for the lane beside it. Reference has a strong red streak there (134,67,61) | Turn the light red, then make the streak 3 to 4 times stronger; see fix 1 |
| Second traffic light on the corner pole (x 0.095, y 0.68) | Same: colour on the pole, wall and sidewalk near it | present, weak | Green halo on the lamp housing only; the brick beside it stays dark | Add a short-range point light term at the lamp |
| Streetcar headlights (x 0.80 to 0.83, y 0.82) | Bright pool on the road ahead, visible beams in falling snow, reflection toward the camera | missing | Two white discs with glow; the road right of the nose is no brighter than elsewhere and no cone shows in the snow | Add two spot-light terms aimed down the track and brighten flakes inside the cones |
| Lit streetcar interior | Window-shaped light on the ground beside the car; reflection in the wet road | partly | The red and white body mirrors in the wet lane (x 0.30 to 0.60, y 0.88 to 0.98). No separate bright window patches on the snow beside the car | Add a soft rectangular light per window band on the ground, falling off within about 3 m |
| Street lamps (x 0.21 y 0.52; x 0.48 y 0.57; row receding at left) | Each lights the ground and wall under it; flakes brighten near it | partly | Flakes get denser and brighter around the receding lamps (far street crop). The pavement under the nearest left lamp shows no pool | Give each lamp an inverse-square ground term |
| Warm shop windows, left corner | Warm patch on the sidewalk in front | present | Warm brown tint on the sidewalk at the pole base (x 0.17, y 0.93) | none |
| Distant cars (x 0.20 and 0.25, y 0.82) | Tail-light and headlight streaks on the wet road toward the camera | missing | Two cars with red tail lights and one white headlight pair between them; the road in front of them carries no red or white streak | Add vertical streak reflections under each light, lengthened by roughness |
| Wet asphalt | Stronger reflection at grazing angle, darker and matte where snow or slush lies | present | Reflection is strongest far from the camera and broken by snow patches | Reduce the per-pixel sparkle noise in the reflection (x 0.35 to 0.55, y 0.90 to 0.98); it reads as dither, not as wet grain |
| Steady snowfall | Snow rests on up-facing surfaces: wires, sills, curbs, roofs, tram roof, balcony edges | partly | Present on wire tops, window sills of the left building, curbs and road patches. The tram roof is clean red; balcony slabs of the right tower and the roof edge of the low brick building show no snow | Add a normal-facing-up snow mask to the tram roof, roof parapets and balcony slabs |
| Steady snowfall | Distance loses contrast; far lights soften | present | Far street contrast 0.087 against 0.166 near (ratio 1.90; reference 1.24) | none; slightly heavier than the reference |
| Snowfall, any wind | All flakes share one drift direction | not checkable | Flake blur is near vertical everywhere in this frame; direction over time needs frames | Deliver the four frames |
| Traffic and people passing | Tire tracks and dirty slush in the lanes, clean snow elsewhere | partly | Two curved tracks and rails are visible in the mid road (y 0.86 to 0.90); the foreground lane has snow islands but no ruts and no brown slush | Add paired dark ruts along the lane and a brown-grey slush tint at their edges |

## Physics and motion
Frames judged: 1 (the brief requires 4 at 1/30 s steps; only `frame.png` is in the folder). motion.py region: not run.

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Precipitation falls down, continuously, whole frame | not checkable | Flakes are present over the whole still. Travel cannot be judged from one frame | Deliver f0 to f3; then run motion.py on the sky region |
| Fall speed in the range 0.5 to 1.5 m/s, sway smaller than fall | not checkable | Needs frames and a scale (tram floor-to-roof about 3.6 m gives px per m) | Same |
| Near flakes larger, blurrier and faster than far ones | partly, speed not checkable | A few large soft flakes (x 0.24, y 0.09; x 0.01, y 0.33) among many small ones, so size layering exists. Screen speed needs frames | Same |
| Flakes pass behind near objects | not checkable | Small flakes sit in front of the tower, the high-rise and the tram alike; a still cannot show whether far layers are hidden by near geometry | Debug view with one far layer only |
| Flakes brighter in light cones, faint in the dark | partly | Denser and brighter around the receding lamps; flakes over the dark sky are as bright as flakes in front of the lit tram | Multiply flake brightness by local light, keep a faint base |
| Shared wind direction | not checkable | See above | Deliver frames |
| A light source lights surfaces near it | breaks in places | Headlights and the nearest lamps glow without a ground pool (see derived consequences) | Fix 4 |
| Contact points darker | breaks | The tram underside meets the track bed in an even dark band with no contact shadow gradient (x 0.35 to 0.83, y 0.87); the left pole meets the sidewalk with no darkening | `calcAO` into ambient only |
| Light is steady frame to frame | not checkable | One frame | Deliver frames |
| Reflection sits vertically below its source | holds | The tram body reflection sits directly under the tram; the green patch sits under the arm light | none |
| Wet surfaces darker, dry or snowy ones matte | holds | Snow islands are matte and light, wet lane dark and mirror-like | none |
| Far objects lose contrast and shift to the fog colour | holds | near/far contrast 1.90; far street and tower base fade to blue-grey | none |
| Objects show more than one face | holds | Tram, corner building and high-rise each show two faces in perspective | none |
| Loop of 6 s has no seam, speed tied to time | not checkable | Needs frames at iTime 0 and 6, or the source | Deliver a frame pair at t and t+6 |
| Streetcar stays stopped | not checkable | One frame | Deliver frames |

Night city and snow profiles (weather-profiles.md), lines not already covered above:

| Profile line | Status | Evidence |
|---|---|---|
| Sky not black, dim warm or neutral glow near the horizon, darker overhead | partly | Sky is lighter low down (74,84,98 at x 0.32, y 0.55) than at the top (53,64,89), but the low sky is cool blue-grey, not warm. Reference low sky is 113,107,118 |
| Many small sources with separate colours | present | Warm windows, white lamps, green signals, red tail lights and aircraft lights stay distinct |
| Most of the frame dark, shadows keep faint shape | present | Near-black pixels 0.00 %, median 0.262 (reference 0.235) |
| Lit windows vary | present | Right tower: irregular lit units, mostly warm, a few cool. Each lit unit is a block of 2 to 4 flat colour rectangles, which reads as low-resolution mosaic at x 0.72 to 0.80, y 0.05 to 0.15 |
| Ground snow bright, takes the city's warm tint | partly | Snow is bright but blue-neutral everywhere (road blue/red 1.03; reference 0.78) |
| Flakes visible against dark as faint specks | present, too strong | Flakes over the sky are full white |
| Tracks and dirty slush where cars pass | partly | See derived consequences |

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | 16:9 landscape, 1920x1080 | Yes | Yes | not stated | ok | File is 1920x1080 |
| 2 | Street-level corner camera, normal-to-wide lens, slight upward tilt, as in reference | Yes | Yes | not stated | ok | Tram spans x 0.345 to 0.835, y 0.61 to 0.89 (reference 0.35 to 0.83, 0.62 to 0.92); tower top at y 0.03 in both |
| 3 | Wet, slushy asphalt with tire tracks | Yes | Partly | "Wet asphalt with reflections of the lights" | execution error (partial) | Wet mirror lane and snow islands present; two faint tracks mid road; no slush colour, no ruts in the foreground |
| 4 | Snow along the sidewalk edges | Yes | Yes | "Snow settled along the curbs and sidewalks" | ok | White bank on the left curb (x 0.03 to 0.16, y 0.88 to 0.97) and along the right side |
| 5 | Red traffic-light glow reflected on the wet road | Yes | No | not claimed | execution error | The only signal reflection is a faint green patch (58,63,67) at x 0.23, y 0.91. Red on the road comes from the tram body, not from a signal |
| 6 | Modern red-and-white low-floor articulated streetcar, three sections, right half | Yes | Yes | "red-and-white, three-section low-floor streetcar on the right half" | ok | Two black articulation joints at x 0.42 and 0.55 give three sections |
| 7 | Streetcar stopped at the red light | Yes | No | "traffic light ... showing green" | execution error | The signal facing the scene is green, so "stopped at red" does not read. Whether the car is stationary is not checkable from one frame |
| 8 | Lit interior with seated passengers as silhouettes | Yes | Yes | "lit interior and passengers" | ok | Seven dark head-and-shoulder shapes in the windows, plus a driver shape in the windshield |
| 9 | Headlights glowing | Yes | Yes | not claimed | ok | Two white discs with glow at x 0.80 and 0.825, y 0.82 |
| 10 | Front destination sign glowing | Yes | Partly | not claimed | execution error (partial) | Five small yellow slanted bars on the roof cap above the windshield (x 0.75 to 0.79, y 0.64). They are lit but do not read as a sign panel; reference has an amber text panel inside the top of the windshield |
| 11 | Pantograph touching the overhead wire | Yes | Unsure | not claimed | not readable | Invisible at normal exposure. At gamma 2.2 a thin grey arm and bow appear above the middle section (x 0.44 to 0.47, y 0.56 to 0.63). Contact with a wire cannot be confirmed; a crop at 3x without snow would settle it |
| 12 | Wires and hangers crossing the upper frame diagonally | Yes | Yes | "Overhead trolley wires crossing the frame" | ok | Two diagonals cross at x 0.40, y 0.14; small hanger ticks along them; more wires across the right tower |
| 13 | Thin lines of snow on top of the wires | Yes | Yes | not claimed | ok | White upper edge on the two main diagonals (x 0.20 to 0.35, y 0.00 to 0.10; x 0.47 to 0.65) |
| 14 | Brick corner building at left with warm lit shop windows | Yes | Yes | "brick corner building on the left with warm lit windows" | ok | Dark red-brown wall, warm window at x 0.04, y 0.52, warm shopfront at x 0.00 to 0.10, y 0.70 to 0.85. Brick pattern is barely visible |
| 15 | Utility pole with a traffic-light arm showing red | Yes | No | "A traffic light on the left pole, showing green" | execution error | Lamp core mean RGB 219,253,247 with a green halo; top two lenses dark. Reference lamp is red (251,196,170 core, red halo). The maker reported the colour truthfully but did not flag it as a deviation from the brief |
| 16 | Street lamps receding down the street | Yes | Yes | "Warm street lamps along the street" | ok, claim inexact | Row of at least seven lamps shrinking toward x 0.20, y 0.78. They render neutral white, not warm; the reference lamps are also white, so the pixels are closer to the reference than the claim is |
| 17 | Street vanishing toward left-centre | Yes | Yes | not stated | ok | Rails and curbs converge near x 0.21, y 0.82 |
| 18 | Distant car headlights | Yes | Partly | "Distant cars with headlights at the far end" | ok, thin | Two cars seen from behind with red tail lights and one white pair between them. Reference shows a cluster of oncoming headlights |
| 19 | Distant red traffic lights | Yes | Yes | not claimed | ok | Red points at x 0.31, y 0.72; x 0.24, y 0.77; x 0.20, y 0.76 |
| 20 | Bare trees fading into haze | Yes | Partly | not claimed | not readable | Thin pale branch scribbles at x 0.15 to 0.18, y 0.63 to 0.78 and right of the tram nose (x 0.83, y 0.70); no trunks or crowns read at normal size |
| 21 | Dark glass residential tower with balconies and irregular lit windows, right | Yes | Yes | "dark glass residential tower on the right" | ok | Balcony slabs project on the left face; lit units are irregular |
| 22 | Low brick building behind the streetcar | Yes | Yes | implied in item 10 of the report | ok | Dark red block at x 0.48 to 0.72, y 0.40 to 0.62 with warm windows |
| 23 | Construction crane behind it | Yes | Yes | "crane behind the low brick building, to the right of the tower" | ok | Pale lattice jib from x 0.44, y 0.47 up to a red light at x 0.51, y 0.30. Faint but readable at normal size |
| 24 | CN Tower left of centre, above everything, main pod lit | Yes | Yes | "CN Tower rising between the buildings in the centre, with a lit observation pod" | ok, claim inexact | Tower axis at x 0.39 (reference 0.38). Pod underside bright white with a row of lights |
| 25 | CN Tower real proportions (553 m, pod 336 to 356 m, SkyPod 447 m, antenna from 457 m) | Yes | Partly | not claimed | execution error (partial) | Top y 30 px, SkyPod y 175 px, pod centre y 323 px: (top to SkyPod)/(top to pod) = 0.49, real 0.51, so heights hold. The pod is too wide: width 110 px against 293 px from top to pod = 0.375; in the reference the same ratio is 0.28. The pod reads as an oversized flat disc |
| 26 | Deep blue night sky | Yes | Yes | not claimed | ok | Top sky 53,64,89 (reference 41,63,94) |
| 27 | Faint warm city glow near the horizon | Yes | No | "Soft fog in the distance" | execution error | Low sky and haze are cool blue-grey (74,84,98; far street blue/red 1.04, reference 0.93). No warm tint anywhere near the horizon |
| 28 | Snow falls across the whole frame | Yes | Yes (still) | "Steady snowfall across the whole frame" | ok for coverage; "steady" not checkable | Flakes in every part of the frame |
| 29 | Snow settles where real snow would | Yes | Partly | "Snow settled along the curbs and sidewalks" | execution error (partial) | Wires, sills, curbs yes; tram roof, parapets and balconies no |
| 30 | Motion in real time, seamless 6 s loop | Yes | Unsure | not claimed | not checkable | One frame |
| 31 | Deliverable: four frames at iTime 2.0 + k/30 | Yes | No | "Delivered scene.glsl and a still at iTime 2.0" | execution error | One frame exists. The maker states this itself |
| 32 | Deliverable: scene.glsl | Yes | Unsure | "Delivered scene.glsl" | not checkable | Not in the folder I was given; cannot confirm or deny |

Summary: 32 items, 19 ok (items 16 and 24 with an inexact claim, item 18 thin), 9 execution errors (5 full: 5, 7, 15, 27, 31; 4 partial: 3, 10, 25, 29), 0 false claims, 0 prompt errors, 2 not readable (11, 20), 2 not checkable (30, 32).

Anti-leniency check: no item was marked delivered on the maker's word; every "ok" above has a region. The maker made no claim that fails against the pixels. Its report is honest about the green light and the single still, but it lists both as plain facts and not as deviations from the brief.

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | present | Tram body, road in front of the tram, under the near lamps | White and red panels are one flat value along the whole car; headlights and near lamps glow without lighting the ground; no contact shadow under the car or at the pole base |
| 2. Materials | severe | Tram, right tower | The tram is flat grey-white and flat red with one soft highlight on the roof edge; no clear-coat reflection of the street, no dirt or slush spray on the skirt, windows are plain white cards with no seats, poles or reflections. Tower glass is a uniform blue-grey grid with no reflection of the sky or street |
| 3. Micro detail and edges | present | Tram nose and door frames, left building, lit windows of the right tower | Knife-sharp box edges and straight facets on the tram nose where the real car is curved; brick pattern barely visible; lit apartments are 2 to 4 flat rectangles each. Whole-frame flat tiles 11.8 % (reference 18.0 %), so the lack is in shape and material, not in texture amount |
| 4. Scale and proportion | present | CN Tower pod; tram nose | Pod about a third too wide for the tower compared with the reference (0.375 against 0.28). Tram nose is a faceted wedge; the real Flexity nose is rounded with a large curved windshield |
| 5. Camera | clear | Whole frame | Low corner camera, wide lens, upward tilt and two-face perspective match the reference. Lamp glare stars are present |
| 6. Atmosphere and depth | present | Far street, low sky | Haze separates layers well (near/far contrast 1.90) but it is one cool colour; it does not pick up warm city light |
| 7. Color and tone | present | Whole frame | Colorfulness 0.095 against 0.128 in the reference: the warm half of the palette is missing (road blue/red 1.03 against 0.78, tram 0.90 against 0.76). The tram region is much brighter than the reference (0.454 against 0.322) because its panels are evenly lit. Clipping is fine (0.02 %) |
| 8. Motion and physics | not checkable | Whole frame | One frame. This cause cannot be marked clear |

## Fixes, in order of impact
1. **Traffic lights red** at **the arm signal (x 0.25, y 0.45) and the corner-pole signal (x 0.095, y 0.68)**: light the top lens red, darken the bottom lens, and tint the halo red. Next render should show: top lens core red-white with a red halo, no green anywhere on the signals.
2. **Red signal glow on the wet road** in **the left lane below the arm (x 0.20 to 0.35, y 0.85 to 1.00)**: add a vertical streak reflection of the red lamp, stretched by road roughness, plus a second shorter one for the pole signal. Next render should show: a red streak whose mean red channel is at least twice its green channel in that region (reference patch 134,67,61).
3. **Deliver the four frames** at **iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30**, plus one pair at iTime 0.0 and 6.0. For the snow, scroll the particle coordinate itself and pick the fall speed so that speed times 6 s is a whole number of cells. Next render should show: motion.py reports downward travel of 0.5 to 1.5 m/s at scene scale, larger for near flakes, and the 0 s and 6 s frames are identical.
4. **Lights must light things** at **the tram headlights, the two nearest street lamps and the tram window bands**: add a spot or point term with inverse-square falloff for each, and brighten flakes inside the headlight cones. Next render should show: a bright pool on the track ahead of the nose, a pool under each near lamp, soft window-shaped patches on the snow beside the car.
5. **Tram material and shape** on **the streetcar**: shade it with `shadePBR` and `fresnelSchlick` so the paint carries a clear-coat reflection of lamps and sky; vary roughness with `fbm`; add slush spray on the lower skirt and a snow dusting on the roof; round the nose with `sdRoundBox` or `opRound`; put seats, stanchions and a faint outside reflection in the windows. Next render should show: brightness varying along the car side with the lamp positions, a visible highlight line on the roof curve, no flat card windows.
6. **Warm city glow** in **the low sky and the haze (y 0.45 to 0.80 between the buildings)**: tint the fog and the horizon sky toward warm grey where the street lights are, keep the top of the sky deep blue; use `distanceFog` with a colour that follows the lights in that direction. Next render should show: low-sky blue/red ratio below 1.0 (now about 1.3; reference about 1.04 at the horizon patch) while the top stays blue.
7. **CN Tower pod width** at **the tower (x 0.39, y 0.27 to 0.33)**: narrow the pod by about a quarter so pod width over top-to-pod height is near 0.28, and give it the stacked ring profile instead of one flat disc. Next render should show: that ratio between 0.26 and 0.30 in a crop.
8. **Snow on up-facing surfaces** on **the tram roof, roof parapets and balcony slabs**: mask by upward normal with a noisy edge. Next render should show: a thin white line on each of those edges.
9. **Slush and tire tracks** in **the foreground lane (y 0.88 to 1.00)**: paired dark wet ruts following the lane, brown-grey slush at their edges. Next render should show: two continuous dark bands reaching the bottom edge.
10. **Readable pantograph and trees** at **the tram roof (x 0.44 to 0.47, y 0.56 to 0.63) and both sidewalks**: raise the pantograph's brightness against the building behind it (a rim from the nearby lamp is enough) and end its bow on a wire; thicken the tree trunks and main branches. Next render should show: both readable at normal exposure without brightening.
11. **Destination sign** at **the top of the windshield**: replace the five slanted bars with one amber panel with dot-matrix text inside the glass. Next render should show: a single glowing amber rectangle that reads as a sign.
12. **Flake brightness and reflection noise** over **the dark sky and the wet lane**: scale flake brightness by local light with a faint base, and filter the sparkle in the road reflection. Next render should show: flakes over the sky dimmer than flakes near lamps; no pixel-level dither in the reflection.

## Version comparison (if two versions)
One version only.

## Taste notes (not part of the brief)
- The star-shaped glare on the street lamps is strong for a scene this soft; a rounder bloom would sit better with the snow.
- The green signals, although wrong for the brief, show that the signal halo work is good; the same halo in red will carry the scene.

## Measurements
Stand-in script, same formulas as measure.py where listed; frame value first, reference in brackets.

- Tone: mean 0.299 (0.262), median 0.262 (0.235), p95 0.643 (0.540), dynamic range 0.771 (0.704), near-black 0.00 % (0.01 %), clipped 0.02 % (0.09 %).
- Detail: median tile std 0.0369 (0.0329), flat tiles 11.8 % (18.0 %).
- Depth (near = road, far = far street): near/far contrast 1.90 (1.24); blue/red near 1.03 (0.78), far 1.04 (0.93).
- Colorfulness: 0.095 (0.128).
- Regions, brightness / contrast: sky 0.281 / 0.086 (0.280 / 0.065); tower 0.330 / 0.112 (0.335 / 0.090); streetcar 0.454 / 0.201 (0.322 / 0.200); road 0.323 / 0.166 (0.315 / 0.157); left building 0.214 / 0.139 (0.204 / 0.144); right tower 0.246 / 0.138 (0.180 / 0.090); far street 0.374 / 0.086 (0.451 / 0.146).
- Colour samples, mean RGB: arm signal lamp 219,253,247 (reference 251,196,170); road under the signal 58,63,67 (reference red streak 134,67,61); top sky 53,64,89 (41,63,94); low sky 74,84,98 (113,107,118).
- Tower pixel positions in frame.png: antenna top y 30, SkyPod y 175, pod y 293 to 353, pod width 110 px, axis x 745.
- Not computed: Laplacian variance, edge sharpness, line-direction shares, all motion.py values.
