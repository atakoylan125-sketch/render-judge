# Render Judge report: Toronto streetcar at night in snowfall, round 1 (frame.png)

**Verdict:** FIX THEN SHIP. The composition, camera and landmark placement match the reference, but the traffic light is green where the brief demands red, no snow has settled anywhere despite the maker claiming it, the road has no slush or tire tracks, and motion and the 6 s loop cannot be verified because only one frame was delivered.

Inputs used: `frame.png` (1920x1080, the only output frame), `brief.txt`, `maker_report.txt`, `reference.png` (2720x1536). No shader source (`scene.glsl`) and no frame sequence are in the folder, so fixes point at scene parts, not code lines, and every motion rule is `not checkable`.

## What I see (before reading the maker's report)

1. Subject: a red-and-white articulated streetcar sits on the right half of a city street at night, with a tall concrete tower with a lit pod behind it, left of centre.
2. Framing: low street-level camera at a sidewalk corner looking down the street with an upward tilt; buildings lean inward strongly, wires cross the sky in an X.
3. Light: several white street lamps with star flares, warm lit windows, a bright streetcar interior and two green traffic signals on the left; the sky is a flat mid blue.
4. Materials: flat, clean, evenly coloured surfaces; brick has a faint course pattern, the glass tower is flat blue panels with cream rectangles, the streetcar is flat red and flat white, the road is a smooth mirror.
5. Atmosphere: round white snow dots over the whole frame, a few large blurred near flakes, and a pale grey haze that swallows the far end of the street; no snow lies on the ground, roofs or ledges.

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Green traffic signals (left pole arm x 0.25, y 0.43; lower head x 0.10, y 0.66) | Their colour spills on the pole, sidewalk and wet road | present | Green speckled streaks on the sidewalk and road, lower left (x 0.08 to 0.25, y 0.85 to 1.0) | Keep the mechanism, change the colour to red (see fix 1) |
| Streetcar stopped beside a signal | The signal it obeys shows red | missing | Both visible signal heads on the left show green, lamp at the bottom of the head; the streetcar is stationary next to a green light | Light the top lamp red on both heads |
| Lit streetcar interior | Window light reflects on the wet road below the car and spills onto the ground beside it | present (reflection), missing (spill) | White and red vertical streaks under the car, x 0.34 to 0.82, y 0.88 to 1.0; no brighter ground patch beside the car, only a grey band under the skirt | Add a soft warm-white pool on the road along the car side, falling off within about 3 m |
| Streetcar headlights (x 0.80 to 0.83, y 0.82) | Bright pool on the road ahead, beams visible in falling snow, reflection toward camera | missing (pool, beams), present (glow) | Two white discs with a small halo; the road in front of the car (x 0.83 to 1.0, y 0.86 to 0.95) is no brighter than elsewhere; no cone in the snow | Add a headlight spot term on the road and a faint forward cone that brightens flakes inside it |
| Street lamps (x 0.21 y 0.52; x 0.48 y 0.57; receding row x 0.20, y 0.64 to 0.78) | Each lamp lights the wall, pole and ground near it; snow is brighter in its cone | partly | Flakes are denser and brighter around the receding lamps (mid-left) = present. The lamp at x 0.48, y 0.57 has a large star flare but the brick wall directly behind it is not brighter than the rest of that wall | Add an inverse-square point-light term per lamp onto nearby walls and road |
| Warm shop windows, lower left | Warm light patch on the sidewalk in front | present | Sidewalk in front of the shop is warm tan, fading toward the curb | none |
| Wet road | Reflections sit vertically below their sources, stronger at grazing angles, broken by a rough surface | partly | Streaks are vertical and below sources (lamp streak at x 0.19, tail lights at x 0.20). The whole road is equally mirror-like: road detail 7.55 vs 49.5 in the reference (laplacian_var x1e4), contrast 0.09 vs 0.155 | Break the mirror with roughness variation, slush and tracks (fix 3) |
| Steady snowfall, falling for a while | Snow lies on up-facing surfaces: roofs, ledges, sills, balcony edges, streetcar roof, wire tops, curbs, sidewalk | missing | Roof edges of the brick buildings (x 0.47 to 0.72, y 0.40 to 0.52; x 0.72 to 1.0, y 0.55) are dark lines; streetcar roof is clean red; sidewalk is bare tan planks; curb is a dark red edge | Add a snow layer driven by the surface normal's up component (fix 2) |
| Steady snowfall on a trafficked road | Dirty slush, ruts and tire tracks where cars pass, cleaner snow where they do not | missing | Road is a uniform dark mirror from curb to curb, lower 14% of frame | Fix 3 |
| Snow and haze in the air | Distant lights soften, contrast drops with distance | present, too strong | Far end of street is a pale lavender wall; far contrast 0.087 vs 0.151 in the reference; near/far contrast ratio 1.57 vs 1.14 | Lower fog density about one third; tint it with the lamp colour near the lamps |
| Stopped streetcar on a street | It rests on rails set in the road | missing | No rails or track bed under or ahead of the car; the car sits on a grey band (x 0.34 to 0.84, y 0.86 to 0.90) and reads as floating | Draw two rail lines in the road under the car, continuing toward the camera and the vanishing point; add contact darkening under the skirt |
| Wind | Flakes, any loose thing lean the same way | not checkable | One frame. Blurred near flakes are elongated near-vertically, which suggests little wind | Needs 3+ frames |

Severe (a viewer notices within two seconds): the streetcar waiting at a green light, and a snowstorm with no snow lying anywhere.

## Physics and motion

Frames judged: 1 (iTime 2.0 per the maker). motion.py region: not run, a single frame cannot show motion. The brief required four frames at 1/30 s steps; they are not in the folder.

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Snow falls down continuously across the whole frame, 0.5 to 1.5 m/s | not checkable | One frame. Would be settled by the four frames at 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30 s and `motion.py --dt 0.0333 --roi` on the sky (x 0.45 to 0.62, y 0.05 to 0.35) | Deliver the frames |
| Fall speed larger than sway | not checkable | One frame | Deliver the frames |
| Near flakes larger, blurrier, faster than far ones | partly (size only) | Size and blur vary: large soft flakes at x 0.25 y 0.09 and x 0.0 y 0.46, small sharp dots elsewhere. Speed not checkable | Deliver the frames |
| Flakes pass behind near objects, in front of far ones | unsure | Flakes are drawn over the streetcar, pole and near buildings, which is correct for flakes between camera and object; no case found that proves a flake is hidden behind the near pole. A crop sequence around the left pole (x 0.10 to 0.14) over 4 frames would settle it | If no depth test exists, compare each layer's virtual distance with scene depth |
| Flakes brighter in light cones, faint in the dark | holds | Mid-left lamps (x 0.16 to 0.22, y 0.60 to 0.78) show dense bright specks; flakes against the dark right tower are dimmer | none |
| Light sources light nearby surfaces | breaks (partly) | See derived consequences: lamp at x 0.48 y 0.57 and the headlights light nothing | Per-lamp point-light term |
| Contact points are darker | breaks | Streetcar: no dark contact line at the skirt, a mid-grey band instead (x 0.34 to 0.84, y 0.86 to 0.90). Left pole base meets the sidewalk with no darkening (x 0.11, y 0.87) | Ambient occlusion on ambient and bounce terms |
| Light is steady | not checkable | One frame. Risk: reflections on the road are built from stochastic speckle (visible grain in every streak, lower frame); if the noise is seeded per frame it will shimmer | Seed the reflection noise from position, not time; check frame-to-frame brightness with motion.py |
| Reflections below their source, Fresnel | holds (position), unsure (Fresnel) | Positions correct. Strength looks equal near and far | Fresnel term on the road |
| Wet surfaces vary: wet dark, dry or snowy matte | breaks | Whole road one mirror; road median tile std 0.031 vs 0.0875 in the reference | Fix 3 |
| Parallax / depth | holds for a still | Foreground pole and sidewalk corner within a few metres of the camera; two faces visible on most buildings | none |
| Far objects lose contrast toward fog colour | holds, overdone | near/far contrast 1.57 (reference 1.14) | Reduce fog density |
| Loop has no seam at 6 s | not checkable | Needs frames at iTime 0.0 and 6.0 (or 5.967 and 0.0) and `motion.py --loop` | Deliver them |
| Streetcar stays stopped | not checkable | One frame | Deliver the frames |

Weather profile lines (night city + snow + reflections):

| Profile line | Status | Evidence |
|---|---|---|
| Night city: sky glows from below, not black, darker overhead | present | Sky RGB 0.18/0.22/0.33 at top, 0.25/0.29/0.38 at y 0.37, lighter toward the horizon |
| Night city: sources keep separate colours | present | White lamps, warm windows, green signals, red tail lights stay distinct |
| Night city: most of the frame dark, detail near lights | missing | Nothing falls dark: 0.0% near-black pixels, p5 luminance 0.122 vs 0.084 in the reference, mean 0.296 vs 0.262. The right tower is evenly lit blue (brightness 0.242 vs 0.179) |
| Night city: lit windows vary | present (weak) | Right tower: irregular pattern, warm and a few cool, but every lit window is a flat cream rectangle with blocky patches, no interior, no blinds |
| Night city: every source lights something | partly | See above |
| Snow: slow, swaying, near flakes larger and faster | not checkable (motion); size present | One frame |
| Snow: settles on up-facing surfaces | missing | No roof, ledge, sill, balcony, streetcar-roof or ground snow anywhere |
| Snow: ground snow brightens the night, takes the city tint | missing | No ground snow; brightness comes from fog instead |
| Snow: contrast drops with distance, distant lights soften | present | Far street lamps and red signals are soft discs in haze |
| Snow: flakes faint in the dark, bright in light cones | present | As above |
| Snow: tracks, ruts, dirty slush where cars pass | missing | Uniform mirror road |
| Reflections: Fresnel | unsure | No visible change of strength with distance |
| Reflections: below the source and darker than it | present | Lamp and tail-light streaks |
| Reflections: glass reflects the street, lit interiors show | missing | Right tower glass is a flat blue fill; no reflection of sky gradient or lamps, no interiors |

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | Landscape 16:9 frame | Yes | Yes | n/a | ok | 1920x1080 |
| 2 | Street-level corner camera, normal-to-wide lens, slight upward tilt, as in reference | Yes | Yes | n/a | ok | Sidewalk corner lower left, vanishing point at about x 0.21, y 0.82 (reference about x 0.19, y 0.80). Convergence is stronger than the reference: lower-half vertical lines 42.8% vs 30.8% |
| 3 | Wet, slushy asphalt with tire tracks | Yes | Partly | "Wet asphalt with reflections of the lights" | execution error | Wet and reflective: yes. Slush and tire tracks: none, in normal view or in 1.8x brightened and 0.6x darkened crops of the lower 20%. Road detail 7.55 vs 49.5 in the reference |
| 4 | Snow along the sidewalk edges | Yes | No | "Snow settled along the curbs and sidewalks" | false claim | Lower left, x 0.0 to 0.40, y 0.80 to 1.0: sidewalk is bare warm tan with plank-like lines, curb is a dark red edge. Checked brightened (1.6x) and darkened (0.6x): no white or pale band appears in either |
| 5 | Red traffic-light glow reflected on the wet road | Yes | No | (signal reported green) | execution error | The glow on the sidewalk and road at x 0.08 to 0.25 is green. Red on the road comes only from the streetcar body and tail lights |
| 6 | Red-and-white, three-section low-floor articulated streetcar on the right half | Yes | Yes | "red-and-white, three-section low-floor streetcar on the right half" | ok | Spans x 0.345 to 0.835 (reference 0.35 to 0.83); two articulation joints at x 0.42 and x 0.55 give three sections |
| 7 | Streetcar stopped at the red light | Yes | No | "A traffic light on the left pole, showing green" | execution error | Signal is green, so the stop has no cause. Whether the car is stationary needs more frames |
| 8 | Lit interior with seated passengers as silhouettes | Yes | Yes | "lit interior and passengers" | ok | Six dark head-and-shoulder shapes in the side windows (x 0.37 to 0.58, y 0.75 to 0.80), one at the cab |
| 9 | Headlights and front destination sign glowing | Yes | Yes | not listed | ok | Two white discs at x 0.80 to 0.83, y 0.82; amber blocks above the windscreen at x 0.75 to 0.79, y 0.64. The sign is abstract blocks, not text |
| 10 | Pantograph touching the overhead wire | Yes | Partly | not listed | execution error | A pale grey angled arm rises from the rear section roof (x 0.44 to 0.47, y 0.59 to 0.68). Its top bar ends near a wire but contact is not readable; it is low-contrast against haze and sits behind the lamp flare. A debug view without fog would settle contact |
| 11 | Wires and hangers crossing the upper frame diagonally | Yes | Partly | "Overhead trolley wires crossing the frame above the street" | execution error | Wires: yes, two main diagonals crossing at x 0.39, y 0.13 plus several thinner spans. Hangers and span hardware: only small V-shaped drips below the main wire; no clamps, insulators or crossing hardware as in the reference upper right |
| 12 | Thin lines of snow resting on top of the wires | Yes | No | not listed | execution error | 4x crop of the upper-left wire: a thin pale outline runs along the underside of the wire with small hanging points; nothing sits on the top edge. Reads as a ghost line or icicles, not settled snow |
| 13 | Brick corner building on the left with warm lit shop windows | Yes | Yes | "brick corner building on the left with warm lit windows" | ok | x 0.0 to 0.12, y 0.30 to 0.87: red brick, warm shop front and one warm upper window |
| 14 | Utility pole with a traffic-light arm showing red | Yes | No | "showing green" | execution error | Pole and arm present (x 0.11 to 0.26). Head at x 0.25, y 0.43 has its bottom lamp lit green; second head at x 0.10, y 0.66 also green. The maker reported this honestly, so it is not a false claim, but it contradicts the brief |
| 15 | Street lamps receding down the street | Yes | Yes | "Warm street lamps along the street" | ok | Row of seven or more lamps shrinking toward the vanishing point, x 0.17 to 0.22, y 0.52 to 0.78. They are neutral white, not warm, which matches the reference |
| 16 | Distant car headlights at the vanishing street | Yes | Yes | "Distant cars with headlights at the far end" | ok | Two cars seen from behind with red tail lights (x 0.20 and 0.25, y 0.81) and one white headlight pair beside the left car |
| 17 | Distant red traffic lights | Yes | Yes | not listed | ok | Red discs at x 0.31, y 0.72 and three smaller ones along the street |
| 18 | Bare trees fading into snowy haze | Yes | Unsure | not listed | not readable | Thin pale branch-like lines beside the second pole (x 0.14 to 0.17, y 0.72 to 0.80) appear only in a 4x brightened crop; at normal size no tree can be pointed at |
| 19 | Dark glass residential tower on the right with balconies and irregular lit windows | Yes | Yes | "A dark glass residential tower on the right" | ok | x 0.65 to 1.0, y 0 to 0.58: balcony slabs at each floor, irregular lit windows. It is mid blue, not dark (brightness 0.242 vs 0.179 in the reference) |
| 20 | Low brick building behind the streetcar | Yes | Yes | implied in item 10 of the report | ok | x 0.72 to 1.0, y 0.54 to 0.86, brick with tall lit windows |
| 21 | Construction crane behind it | Yes | Yes | "A construction crane behind the low brick building, to the right of the tower" | ok | Lattice jib from x 0.44, y 0.47 to x 0.51, y 0.30 with a red tip light. It is pale and semi-transparent against the sky; it stands behind the mid brick block, not the low one |
| 22 | CN Tower left of centre, rising above everything, main pod lit | Yes | Yes | "CN Tower rising between the buildings in the centre, with a lit observation pod" | ok | Shaft at x 0.39 (reference 0.38), tip at y 0.03 (reference 0.03), pod at y 0.30 (reference 0.29), pod underside bright white |
| 23 | CN Tower real proportions (553 m total, pod 336 to 356 m, SkyPod 447 m, antenna from 457 m) | Yes | Yes | not listed | ok | Measured on the frame: tip y 30, SkyPod y 175, pod centre y 325. (pod to SkyPod)/(SkyPod to tip) = 150/145 = 1.03; real = 101/106 = 0.95; reference photo gives about 1.09 under the same tilt. Within tolerance. The base is hidden, so total height cannot be checked. Pod shape is simplified to one saucer with a rim of dots |
| 24 | Deep blue night sky with a faint warm city glow near the horizon | Yes | Partly | not listed | execution error | Deep blue: yes. Horizon glow is neutral grey-lavender, RGB 0.35/0.37/0.41 at x 0.25, y 0.63, with blue above red; it is not warm |
| 25 | Steady snowfall across the whole frame | Yes | Yes (still) | "Steady snowfall across the whole frame" | ok | Flakes in every region of the frame, several sizes. Steadiness needs frames |
| 26 | Snow settles where real snow would | Yes | No | only curbs and sidewalks claimed (see 4) | execution error | No snow on roofs, parapets, sills, balcony edges, streetcar roof, pole tops or ground |
| 27 | Motion in real time, seamless 6 s loop | Yes | Unsure | not listed | not checkable | One frame |
| 28 | Streetcar stays stopped | Yes | Unsure | not listed | not checkable | One frame |
| 29 | Four 1920x1080 frames at iTime 2.0, +1/30, +2/30, +3/30 | Yes | No | "a still at iTime 2.0" | execution error | The maker's own report says one still. Only `frame.png` is in the folder |
| 30 | `scene.glsl` bundled with the skill's tools, `report_round1.md` | Yes | Unsure | "Delivered scene.glsl" | not checkable | No shader file is in the judging folder; the report text is present as `maker_report.txt` |

Summary: 30 items, 15 ok, 10 execution errors (4 of them partial deliveries), 1 false claim, 1 not readable, 3 not checkable, 0 prompt errors.

Anti-leniency notes: items 6, 8, 13, 19, 21, 22 were each confirmed in a crop, not taken from the report. Item 14 was kept as an execution error rather than a false claim because the maker stated "green" openly. The one false claim (snow along curbs and sidewalks) survived the brightened and darkened crop check.

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | present | Right tower, streetcar underside, lamp at x 0.48 y 0.57, road ahead of the headlights | Everything sits at a mid level under a flat blue ambient: 0.0% near-black, p5 0.122 vs 0.084 in the reference. Lamps and headlights glow but light almost nothing nearby. No contact darkening under the streetcar or at pole bases |
| 2. Materials | severe | Streetcar body, right tower glass, road, sidewalk | Streetcar is flat red and flat white with one broad highlight on the roof edge, no panel seams, no dirt, no snow. Glass tower panels are a flat blue fill with no reflection. Road is one uniform mirror. The sidewalk reads as varnished wood planks, not concrete |
| 3. Micro detail and edges | present | Streetcar doors and windows, shop front, lit tower windows | Streetcar windows are plain white rectangles with thin yellow lines; lit tower windows show blocky colour patches like low-resolution textures; edges are knife-sharp with no bevel highlight. Road detail 7.55 vs 49.5 |
| 4. Scale and proportion | clear | CN Tower, streetcar, buildings | Tower ratios measured within tolerance (1.03 vs 0.95 real, 1.09 in the reference under tilt); streetcar length and position match the reference |
| 5. Camera | present | Whole frame | Layout and tilt match. Convergence is stronger than the reference (left building and right tower lean inward harder). No exposure decision: nothing falls dark. Lamp star flares are present; no grain or vignette visible |
| 6. Atmosphere and depth | present | Far end of the street, x 0.15 to 0.35, y 0.60 to 0.85 | Haze is there and separates layers, but it is too dense and one colour: far contrast 0.087 vs 0.151, ratio 1.57 vs 1.14. The crane looks transparent rather than hazed |
| 7. Color and tone | present | Whole frame, sky, shadows | Blacks lifted (median 0.261 vs 0.235, p5 0.122 vs 0.084); colourfulness 0.107 vs 0.128; streetcar region brightness 0.467 vs 0.322, its windows near flat white. No clipping problem (0.02%) |
| 8. Motion and physics | not checkable | n/a | One frame. Cannot be marked clear. Static physics failures are listed above: no settled snow, no slush, green light at a stopped car |

## Fixes, in order of impact

1. **Deliver the four frames** for the whole frame: render iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30 at 1920x1080 as `frames/round2_f0.png` to `f3.png`, plus one pair at iTime 0.0 and 6.0 for the loop. Next render should show: `motion.py --dt 0.0333` on the sky region reports downward motion at a screen speed consistent with 0.5 to 1.5 m/s for the mid layer, near layers faster than far ones, frame-to-frame mean brightness change near zero, and the 0.0 and 6.0 frames identical.
2. **Traffic lights red** on the left pole arm (x 0.25, y 0.43) and the lower head (x 0.10, y 0.66): light the top lamp red, turn the bottom lamp off, and change the spill and road reflection from green to red. Next render should show: red top lamp on both heads, a red vertical streak on the wet road below the arm signal toward the camera, no green anywhere in the lower left.
3. **Settled snow** on every up-facing surface: blend a snow material by the up component of the surface normal (threshold about 0.7, edge broken with `fbm`) on roof parapets, window sills, balcony slab edges, the streetcar roof, pole tops, the traffic-light housing tops, and as a bank along both curbs and the sidewalk edges. Give it a bright, rough, slightly warm-tinted albedo. Next render should show: a white band along the curb in the lower left, white caps on the roof lines at x 0.47 to 0.72 y 0.40 to 0.52 and x 0.72 to 1.0 y 0.55, a thin white layer on the streetcar roof, and nothing on vertical walls.
4. **Slushy road with tire tracks and rails** in the lower 18% of the frame: mix three states with `fbm` and track masks: dark wet mirror inside the tire tracks, rough grey-white slush between and beside them, thin snow near the curbs. Drive roughness from the same mask so reflections are sharp in the tracks and blurred or absent on slush. Add two steel rail lines under the streetcar running toward the camera and the vanishing point. Next render should show: two or more pairs of dark track lines converging to the vanishing point, reflections broken into patches, rails visible under and ahead of the car, and road detail (laplacian_var x1e4) rising from 7.55 toward the reference's 49.5.
5. **Snow on top of the wires** in the upper frame: move the pale line from the underside to the top edge of each wire, a few pixels thick on the two main diagonals, broken into segments with `hash` gaps; replace the hanging V shapes with small clamp and hanger shapes at the crossing and along the span. Next render should show: in a 4x crop of the upper-left wire, a white broken line above a dark wire, and hardware at the crossing point at x 0.39, y 0.13.
6. **Exposure and ambient** for the whole frame: lower the flat blue ambient by roughly half, replace it with `hemisphereLight` from the sky colour, and multiply `calcAO` into ambient and bounce. Let unlit faces of the right tower and the brick buildings fall dark. Next render should show: p5 luminance near 0.08, right-tower brightness near 0.18, some near-black pixels, a dark contact line under the streetcar skirt and at pole bases.
7. **Lamps and headlights light things**: add an inverse-square point or spot term per street lamp onto nearby walls, poles and road, a headlight spot on the road ahead of the streetcar, and a soft interior-light pool along its side. Next render should show: the brick behind the lamp at x 0.48, y 0.57 brighter than the rest of that wall, and a bright patch on the road at x 0.83 to 1.0, y 0.88 to 0.95.
8. **Streetcar material**: use `shadePBR` with a glossy clear-coat for the paint, add panel seams and door outlines with `opEngrave`, round the body edges with `opRound`, replace the flat white windows with a visible interior (seats, poles, ceiling light strips, darker floor) at lower brightness, and add a dirty spray band along the lower skirt. Make the pantograph dark metal so it reads against the haze and end it on the contact wire. Next render should show: streetcar region brightness near 0.32 (now 0.467), readable interior detail behind the passengers, and a pantograph that visibly meets a wire.
9. **Glass tower**: dark base with `fresnelDielectric`, reflecting the sky gradient and nearby lamps; lit windows get warm and cool interiors with varied brightness and blinds instead of flat cream blocks. Next render should show: glass darker than the sky overhead, lit windows that differ from one another in a crop.
10. **Fog and horizon glow**: cut fog density by about one third, tint the fog with lamp colour near lamps, and add a faint warm (red above blue) glow in the sky just above the roofline at the vanishing point. Fog the crane as a solid object instead of blending it by transparency. Next render should show: far contrast near 0.15, near/far ratio near 1.14, horizon sky with red slightly above blue, and bare trees readable as dark branch shapes along the left sidewalk at normal size.
11. **Sidewalk**: replace the plank-like tan surface with grey concrete slabs with joints, wet where bare and snow-covered toward the building and curb. Next render should show: no wood-floor read in the lower left.

## Version comparison (if two versions)

Not applicable: one version.

## Taste notes (not part of the brief)

- The lamp star flares are large; the one beside the streetcar (x 0.48, y 0.57) competes with the headlights for attention.
- The pedestrian silhouette on the left sidewalk (x 0.14, y 0.82) is a good touch and matches the reference's street life.
- Snow density is higher and flakes are rounder and harder-edged than in the reference, which gives a dotted-overlay feel; softer, slightly elongated flakes would sit better.

## Measurements

From `scripts/measure.py frame.png --ref reference.png` (images resized to 960 px wide). The script needs numpy, scipy and pillow, which no system Python on this machine has; it was run in a temporary environment with those three packages.

| Measure | frame.png | reference.png |
|---|---|---|
| Mean luminance | 0.296 | 0.262 |
| p5 luminance | 0.122 | 0.084 |
| Median luminance | 0.261 | 0.235 |
| p95 luminance | 0.66 | 0.54 |
| Dynamic range (p99 minus p1) | 0.742 | 0.704 |
| Near-black pixels | 0.0% | 0.01% |
| Clipped pixels | 0.02% | 0.09% |
| Detail, laplacian_var x1e4 (whole frame) | 33.04 | 37.82 |
| Flat tiles (whole frame) | 12.2% | 18.0% |
| Contrast near (y 0.80 to 1.0) | 0.137 | 0.173 |
| Contrast far (x 0.15 to 0.35, y 0.60 to 0.85) | 0.087 | 0.151 |
| Near / far contrast | 1.57 | 1.14 |
| Blue / red, near and far | 0.86 and 1.00 | 0.79 and 0.91 |
| Lower-half lines: horizontal / diagonal / vertical | 27.4 / 29.7 / 42.8% | 34.2 / 35.0 / 30.8% |
| Colourfulness | 0.107 | 0.128 |
| Road (y 0.86 to 1.0): contrast, laplacian_var, tile std | 0.090, 7.55, 0.031 | 0.155, 49.5, 0.0875 |
| Streetcar (x 0.34 to 0.84, y 0.60 to 0.90): brightness, laplacian_var | 0.467, 76.9 | 0.322, 93.8 |
| Right tower (x 0.65 to 1.0, y 0 to 0.60): brightness, contrast | 0.242, 0.137 | 0.179, 0.088 |
| Tower (x 0.33 to 0.44, y 0 to 0.65): brightness, contrast | 0.320, 0.102 | 0.331, 0.087 |
| Sky (x 0.20 to 0.62, y 0 to 0.40): brightness, flat tiles | 0.276, 40.3% | 0.280, 62.2% |

Hand measurements on frame.png (1920x1080 pixels): CN Tower tip y 30, SkyPod y 175, pod centre y 325, shaft x 740; streetcar x 662 to 1603; vanishing point about x 400, y 885. `motion.py` was not run (one frame).
