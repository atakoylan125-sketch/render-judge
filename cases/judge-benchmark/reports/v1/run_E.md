# Render Judge report: Toronto streetcar, snowy night, round 1 (frame.png)

**Verdict:** REWORK. The layout matches the reference well, but the traffic light is green where the brief and the reference demand red, the crane the maker reports is not in the frame, three of the four required frames are missing so the snowfall and the 6 s loop cannot be judged at all, and the streetcar and buildings read as flat-shaded illustration, not as a photographed street.

## Limits of this judgement (read first)

- **Only one frame was supplied.** The brief requires four frames at 1/30 s steps. Every motion, flicker and loop rule is `not checkable`.
- **`scripts/measure.py` and `scripts/motion.py` could not run.** No Python on this machine has numpy, scipy or pillow, and installing them was outside what I was allowed to do. I did not get the script's metrics (`dynamic_range`, `pct_flat_tiles`, `laplacian_var`, `near_over_far_contrast`, `colorfulness`). As a partial stand-in I took luma and saturation statistics per region with ffmpeg `signalstats` (both images scaled to 960 px wide). They are listed under Measurements and are not the same numbers the skill's script would give.
- **No source was supplied.** `scene.glsl` is not in the folder, so fixes name techniques, not lines.
- Inspection crops (plain, brightened, darkened) are in `_judge_crops/`.

## What I see (before reading the maker's report)

1. A red-and-white three-section streetcar stands on the right half of a snowy city street at night, with a tall concrete tower with a lit disc-shaped pod rising left of centre behind it.
2. The camera is at street level on a left sidewalk corner, looking down the street with an upward tilt, wide enough to hold a brick corner building on the left and a glass tower on the right.
3. Light comes from white street lamps with star-shaped flares, warm windows, the streetcar's white interior and headlights, two green traffic lights on the left pole, and a few small red lights far down the street.
4. Materials are mostly flat single colours: the streetcar is smooth red and grey with paper-white windows and cut-out passengers, the buildings are boxes with a brick pattern or a glass grid, and the road is a dark mirror with white snow patches and rails.
5. Round and slightly elongated snowflakes cover the whole frame at several sizes, and the far end of the street fades into a grey-mauve haze.

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Traffic light (near, left pole) | Its colour glows on the wet road below and tints nearby flakes | Missing as briefed | The light is green; the brief asks for a red glow reflected on the road. Road crop: only a faint green tint at lower left (x about 440 of 1920); the red on the road sits under the streetcar and is the reflection of its red body, not of a signal | Make the signal red, then add its reflection as a vertical red streak below it on the wet lane, as in the reference at lower centre-left |
| Streetcar stopped "at the red light" | The signal it obeys is red | Missing | Near signal and the lower pedestrian-height signal are both green while the car stands still; the far signals down the street are red. The scene contradicts itself | Same fix: red on both heads of the near pole |
| Lit streetcar interior | Bright window patches on the snow and road beside the car, and reflections of the windows in the wet road | Partly | The wet road in front of the car shows a broken reflection of the red and white body (road crop, centre). The snow strip right beside the car is an even grey-white with no brighter patches under the windows | Add a soft cool-white light pool on the ground along the car side, strongest under each window group |
| Streetcar headlights | A bright pool on the road ahead, visible beams in the snow, brighter flakes in the beam | Partly | Two white headlights with glow at the front (front crop). The road ahead of them is no brighter than the rest; no beam, flakes in front of them are no brighter | Add a cone: ground pool 5 to 15 m ahead, plus a snow density/brightness boost inside the cone |
| Street lamps | Each lights the ground and wall under it; flakes brighten inside the cone | Partly | Flakes are denser and brighter around the lamps down the street (mid-ground crop). The sidewalk under the left lamps shows soft light. The lamp right of centre (x about 920, y about 610) sits against a brick wall that stays dark right beside it | Add lamp falloff onto the wall and the car roof below that lamp |
| Warm shop windows, left corner | A warm patch on the sidewalk in front of them | Partly | Sidewalk at lower left is slightly warm-brown, but the snow bank beside it stays neutral grey | Tint the snow near the shop front with the window colour |
| Snowfall, steady | Snow settles on every up-facing surface: roofs, ledges, sills, car roofs, wires, kerbs | Partly | Present on wires (white line on top, tower crop), kerbs, road. Absent on the streetcar roof (dark grey slab, pantograph crop), on the roof edge of the low brick building right, on the balcony slabs of the glass tower, on the parked cars | Add a snow layer where the surface normal points up, on all objects, not only the ground and wires |
| Snowfall | Distance loses contrast; far lights soften | Present | Far end of the street is a grey-mauve haze; far lamps and red lights are soft blobs (mid-ground crop) | none |
| Cars and streetcar on a snowy road | Tire tracks and dirty slush where wheels pass, clean snow elsewhere | Partly | Rails cut dark lines through the snow. The dark wet areas are irregular puddle shapes, not paired ruts running along the lane. Snow is uniformly clean white | Shape the wet areas as lane-parallel wheel ruts; add grey-brown slush at their edges |
| Wet asphalt | Reflections sit below their source, stretched, darker than the source; stronger at grazing angle | Partly | Vertical stretched reflections of the car body and of two dark poles at bottom centre. No reflection of the street lamps or of the far headlights and red lights on the road toward the camera, where the reference has its longest streaks | Reflect every emissive source, not only geometry; far lights should give long thin streaks down the lane |
| Wind | All flakes lean the same way | Not checkable | One frame. Flake elongation is near vertical everywhere, which is consistent with calm air | Supply the four frames |

## Physics and motion

Frames judged: 1 (the brief requires 4 at 1/30 s). motion.py region: not run (one frame, and the script's dependencies are missing).

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Snow falls down continuously across the whole frame | Not checkable | One frame. Flakes are present over the whole frame, which says nothing about whether they travel or blink in place | Deliver frames at t = 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30 |
| Fall speed 0.5 to 1.5 m/s, larger than sway | Not checkable | Needs frames and a scale (streetcar is about 30 m long and spans about 935 px, so roughly 31 px/m at its depth) | Same |
| Near flakes move faster on screen than far ones | Not checkable | Sizes do vary by layer: large blurred flakes at upper left (x about 475, y about 95) and tiny dense ones down the street. Speed needs frames | Same |
| Particles pass behind near objects, in front of far ones | Unsure | Flakes are drawn over the near pole, the streetcar and the far tower alike. Small far-size flakes over the near pole at left would mean an overlay; I cannot tell layer from one frame | A debug view with flakes coloured by depth layer, or the frame sequence |
| Particles brighten inside light cones | Holds, partly | Brighter and denser around the receding street lamps; not brighter in front of the headlights or the lit streetcar windows | Extend the same boost to headlights and window light |
| A light source lights surfaces near it | Breaks, partly | Lamp at x about 920, y about 610: star flare, dark wall right behind it. Headlights: no pool on the road | See fixes 5 and 6 |
| Contact points darker | Holds | Dark band under the streetcar skirt and under the kerb edge | none |
| Light is steady frame to frame | Not checkable | One frame | Frames |
| Reflection sits vertically below its source | Holds for what is reflected | Car body and poles reflect directly below themselves at bottom centre | Add the missing sources |
| Wet surfaces darker, dry or snowy ones matte | Holds | Dark mirror patches against matte white snow in the foreground | none |
| Atmosphere: far objects lose contrast | Holds | Street end fades; the CN Tower shaft is a soft grey against the sky | none |
| Loop every 6 s with no seam | Not checkable | No frames near t = 0 and t = 6 | Deliver a frame at t = 0 and one at t = 6.0 (must be identical) plus t = 5.9667 |
| Streetcar stays stopped | Not checkable | One frame | Frames |

Snow profile (weather-profiles.md): slow sway `not checkable`; near flakes larger and blurrier `present`; settles on up-facing surfaces `partly` (see above); ground snow bright and scattering `present`; contrast drops with distance `present`; flakes visible against dark, bright in cones `present, partly`; tracks and dirty slush `missing`.

Night city profile: sky glow near the horizon `present but weak and not warm` (grey-mauve at the street end, blue everywhere else); many sources with separate colours `present` (white lamps, warm windows, green signals, red far lights); most of the frame dark `missing` (frame mean luma 88 against 74 in the reference, 10th percentile 48 against 39); lit windows vary `present` on the right tower (irregular, different sizes), though each is a flat cream block with no interior; every source lights something `partly`.

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | Four 1920x1080 frames at t = 2.0 + k/30 | Yes | No | "a still at iTime 2.0" | execution error | One frame in the folder, 1920x1080. The maker states one still, so no false claim, but the deliverable is short by three frames |
| 2 | scene.glsl delivered | Yes | Unsure | "Delivered scene.glsl" | not checkable here | The file is not in the judging folder |
| 3 | Camera: street level, sidewalk corner, normal-to-wide, slight upward tilt, as reference | Yes | Yes | not stated | ok | Kerb and sidewalk at lower left, verticals converge upward, vanishing point at about x 0.20, y 0.80 of the frame, same as the reference |
| 4 | Composition matches the reference | Yes | Yes | not stated | ok | Streetcar spans x 0.35 to 0.83, y 0.61 to 0.89 (reference 0.35 to 0.83, 0.62 to 0.91). Tower axis at x 0.385 (reference 0.38). Pod at y 0.30 (reference 0.29) |
| 5 | Wet, slushy asphalt | Yes | Partly | "Wet asphalt with reflections" | ok, weak | Mirror-dark wet patches with reflections at bottom centre. No slush: snow is clean white with sharp blob edges |
| 6 | Tire tracks | Yes | No | not claimed | execution error | Only the rails run along the lane; wet areas are puddle blobs, not paired ruts |
| 7 | Snow along sidewalk edges | Yes | Yes | "Snow settled along the curbs" | ok | White bank along the left kerb and along the right kerb behind the car |
| 8 | Red traffic-light glow reflected on the wet road | Yes | No | not claimed | execution error | No red signal exists near the camera. Red on the road is the car body's reflection |
| 9 | Streetcar: red and white, low-floor, three sections, right half | Yes | Yes | "three-section low-floor streetcar on the right half" | ok | Two articulation joints at x about 808 and 1052; red upper band and skirt, light grey middle; "white" reads as mid grey |
| 10 | Streetcar stopped at the red light | Yes | No | "showing green" | execution error | Signal above the lane is green |
| 11 | Lit interior with seated passengers as silhouettes | Yes | Yes | "lit interior and passengers" | ok | Seven dark head-and-shoulder shapes in the windows, plus a driver in the cab. They are flat cut-outs on a flat white field |
| 12 | Headlights glowing | Yes | Yes | not stated | ok | Two white lights with glow at the front, x about 1530 and 1585 |
| 13 | Front destination sign glowing | Yes | Partly | not stated | ok, weak | Yellow blocks above the windscreen and on the side; they do not glow and are blocks, not a sign face |
| 14 | Pantograph touching the overhead wire | Yes | Partly | not claimed | not readable | Brightened crop of the roof at x about 860, y about 630: a Z-shaped arm and a head bar are there. At normal exposure it is a faint grey scribble against a dark building, and I cannot confirm the head meets a wire |
| 15 | Wires and hangers crossing the upper frame diagonally | Yes | Yes | "Overhead trolley wires" | ok | Several diagonal wires crossing in an X above the tower, small hanger ticks on them |
| 16 | Thin lines of snow on top of the wires | Yes | Yes | not claimed | ok | White line on the upper side of each wire, clear in the tower crop |
| 17 | Left: brick corner building with warm lit shop windows | Yes | Yes | "brick corner building ... warm lit windows" | ok | Brick pattern, warm bay window, lit shop front at lower left |
| 18 | Utility pole with traffic-light arm showing red | Yes | No | "showing green" | execution error | Pole and arm are there (arm tip at x 487, y 440); the lamp lit is the bottom one, green. A second head lower on the pole is also green. The maker reported green openly, so this is not a false claim; it is a known miss shipped anyway |
| 19 | Street lamps receding down the street | Yes | Yes | "Warm street lamps" | ok, colour claim wrong | A row of lamps shrinking toward the vanishing point at left. They are neutral white, not warm |
| 20 | Street vanishing left-centre with distant car headlights | Yes | Yes | "Distant cars with headlights" | ok | Two cars seen from behind with red tail lights at x about 390 and 478, y about 880, and one pair of white headlights between them |
| 21 | Distant red traffic lights | Yes | Yes | not claimed | ok | Four small red glows between x 300 and 600, y 780 to 830 |
| 22 | Bare trees fading into haze | Yes | Partly | not claimed | not readable | Thin branch lines beside the left pole (x about 300 to 340, y 700 to 850) and beside the car front. At normal size they read as scratches, not trees |
| 23 | Right: dark glass residential tower with balconies and irregular lit windows | Yes | Yes | "dark glass residential tower" | ok | Glass grid, projecting slabs, cream windows at irregular positions |
| 24 | Low brick building behind the streetcar | Yes | Yes | implied in item 10 of the report | ok | Brick block behind the car front with lit ground-floor glazing |
| 25 | Construction crane behind it | Yes | No | "A construction crane behind the low brick building, to the right of the tower" | **false claim** | Region x 760 to 1320, y 240 to 720 cropped and viewed at gamma 2.5 and gamma 0.6: sky, wires, a mid-rise brick block, a street lamp. No mast, no jib, no silhouette. In the reference the crane stands at x about 0.43 to 0.49, y 0.32 to 0.55 |
| 26 | CN Tower, left of centre, rising above everything | Yes | Yes | "rising between the buildings in the centre" | ok | Axis at x 0.385, tip at y 0.03, above every roof |
| 27 | CN Tower main pod lit | Yes | Yes | "lit observation pod" | ok | White underside and a ring of small warm lights |
| 28 | CN Tower real proportions (553 m, pod 336 to 356, SkyPod 447, antenna from 457) | Yes | Partly | not claimed | execution error (pod shape) | Heights hold: tip y 30, SkyPod y 178, pod y 325 gives (tip to SkyPod)/(tip to pod) = 0.50 against 0.51 real. Pod width does not: about 110 px wide against 295 px for tip-to-pod, ratio 0.37; the reference gives about 0.28. The pod is a thin, wide saucer, about a third too wide, and lacks the deeper tapered body under the ring |
| 29 | Deep blue night sky | Yes | Yes | not claimed | ok | Sky region: mean luma 75 (reference 73), blue hue |
| 30 | Faint warm city glow near the horizon | Yes | Partly | "Soft fog in the distance" | execution error | Haze at the street end is grey-mauve. Sky saturation 13 against 19 in the reference; no warm band above the roofs |
| 31 | Snow falls across the whole frame | Yes | Yes (in this frame) | "Steady snowfall across the whole frame" | ok for the still | Flakes in every part of the frame at several sizes. "Steady" is a motion claim and is not checkable |
| 32 | Snow settles where real snow would | Yes | Partly | "Snow settled along the curbs and sidewalks" | execution error | See derived consequences: none on the car roof, the building roofs, balconies or cars |
| 33 | Real-time motion, seamless 6 s loop | Yes | Not checkable | not claimed | not checkable | One frame |
| 34 | Report file report_round1.md | Yes | Unsure | n/a | not checkable here | I was given maker_report.txt; the content is a feature list with no "what I changed" |

Not checkable by audit (judged under realism): "recreate this exact scene", "as closely as you can".

Summary: 34 items, 20 ok (3 of them weak), 8 execution errors, 1 false claim, 0 prompt errors, 2 not readable, 3 not checkable.

Two smaller claim errors that sit inside passed items: "warm street lamps" (they are white) and the tower "in the centre" (it is left of centre, which is what the brief wants).

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | present | Lamp at x 920, y 610; headlights; snow strip beside the car | Sources glow and flare but light little around them. Whole frame is lifted: 10th-percentile luma 48 against 39 in the reference, so nothing falls into real night shadow |
| 2. Materials | severe | Streetcar body and windows; right tower windows | The car is two flat colours with one soft highlight stripe on the red band. Windows are flat white rectangles with cut-out people; no seats, poles, glass reflection or door seals. Lit tower windows are flat cream blocks |
| 3. Micro detail and edges | present | Streetcar, building boxes, far mid-rise at x 500 to 700 | Hard box edges with no bevel highlight; stepped pixel edges on the car's diagonal front pillar; far windows are large square blocks. Brick pattern on the left building is the one surface with real small-scale detail |
| 4. Scale and proportion | present | CN Tower pod | Heights are right, the pod is too wide and too thin (see item 28), so the landmark reads as a saucer on a pole |
| 5. Camera | clear | whole frame | Position, tilt and lens match the reference; a sidewalk and kerb give a near anchor. No grain and no depth of field, which is minor here |
| 6. Atmosphere and depth | clear | street end, tower | Haze grows with distance and the far lights soften. Only the colour is off (grey, not warm) |
| 7. Color and tone | present | road, streetcar | Too bright and too grey. Road mean luma 120 against 86 in the reference; streetcar region 124 against 88; frame saturation 7.6 against 9.5. The "white" of the car and the snow are the same mid grey, so the car does not separate from the ground |
| 8. Motion and physics | not checkable | n/a | One frame. Never clear from a still |

Why it reads as CGI in one line: the layout is a photograph's, the surfaces are an illustration's. The eye lands on the streetcar first, and the streetcar is the flattest object in the frame.

## Fixes, in order of impact

1. **Deliver the four frames** (and one at t = 0 and t = 6.0): without them the snowfall, the flicker and the loop cannot be accepted. Next render should show: `motion.py` on the sky region reports travelling particles moving down, and the t = 0 and t = 6.0 frames are identical.
2. **Traffic lights to red** on the left pole, both heads: light the top lamp, red, with a red halo, and darken the other two. Next render should show: red lamp at about x 487, y 455, and no green anywhere on that pole.
3. **Red glow on the wet road** below that signal: add the signal as an emissive source to the road reflection, stretched vertically (roughness-widened mirror lobe, Fresnel-weighted). Next render should show: a red streak on the dark lane at lower centre-left, below the signal, dimmer than the lamp.
4. **Add the crane** behind the mid-rise right of the tower: a lattice mast and a raised jib as thin dark lines against the sky, with one or two small lights, at about x 0.43 to 0.49, y 0.32 to 0.55. Next render should show: a crane that is visible at normal exposure without brightening. Do not report it until it is.
5. **Give the streetcar real surfaces**: clear-coat reflection on the red and white paint (sky and lamp reflections that vary along the body), panel seams and door seals, a brighter true white for the middle band, glass that partly reflects the street, and an interior with seats, yellow grab poles and ceiling light strips behind the passengers. Next render should show: the car's white band clearly brighter than the snow under it, and windows that are not uniform rectangles.
6. **Make lights cast light**: lamp falloff onto the wall and car roof below each lamp, a headlight pool on the road 5 to 15 m ahead with brighter flakes in the cone, and cool-white window light on the ground along the car. Next render should show: the road in front of the car brighter than the road behind it.
7. **Darken and grade**: lower exposure so the 10th-percentile luma drops from 48 to about 40 and the road mean from 120 to about 90; keep the snow highlights; add a warm band in the haze above the roofs at the street end. Next render should show: frame mean luma near 74 and a visibly warm horizon against the blue sky.
8. **Snow on every up-facing surface**: car roof, roof edges of both brick buildings, balcony slabs, parked car roofs, window sills. Use the surface normal's up component as the mask, with noise at the edge. Next render should show: a white line along the low brick building's roof edge and a dusting on the car roof.
9. **Tire ruts and slush**: replace the puddle blobs with paired lane-parallel ruts, wet and dark inside, with grey-brown slush ridges beside them. Next render should show: two dark tracks running from the foreground toward the vanishing point.
10. **CN Tower pod**: narrow the pod by about a quarter and give it depth: the wider ring on top, a tapered body below it. Next render should show: pod width about 0.28 of the tip-to-pod distance.
11. **Pantograph and trees readable**: lift the pantograph's brightness with a rim from the lamp beside it and make its head visibly meet the wire; thicken the trees into trunks with branching crowns that fade with distance. Next render should show: both recognisable at full-frame size without a crop.
12. **Reflect the emissive sources in the road**: street lamps, far headlights and far red lights as long thin streaks down the lane. Next render should show: white and red streaks on the road between the vanishing point and the camera.

## Version comparison (if two versions)

One version only.

## Taste notes (not part of the brief)

- The star-shaped flares on the lamps are strong and draw the eye away from the streetcar; the reference has soft round halos with only one small star.
- The two round red signs on the pole at the right are a good small detail.

## Measurements

`measure.py` did not run (numpy, scipy and pillow are not installed). The numbers below are ffmpeg `signalstats` on 8-bit luma, images scaled to 960 px wide: Y10 = 10th percentile, Ymean, Y90 = 90th percentile, Sat = mean saturation. Regions are fractions of the frame.

| Region | frame Y10 / Ymean / Y90 / Sat | reference Y10 / Ymean / Y90 / Sat |
|---|---|---|
| Full frame | 48 / 88.3 / 156 / 7.6 | 39 / 73.9 / 118 / 9.5 |
| Sky (x 0.20 to 0.62, y 0 to 0.30) | 65 / 74.6 / 85 / 13.4 | 62 / 73.5 / 84 / 19.2 |
| Tower (x 0.34 to 0.44, y 0 to 0.65) | 67 / 87.3 / 103 / 10.0 | 68 / 88.7 / 108 / 16.0 |
| Road (y 0.86 to 1.0) | 70 / 119.7 / 180 / 3.7 | 47 / 86.4 / 131 / 8.9 |
| Streetcar (x 0.34 to 0.84, y 0.60 to 0.90) | 73 / 123.7 / 191 / 8.4 | 38 / 87.8 / 149 / 11.8 |
| Far street (x 0.18 to 0.34, y 0.60 to 0.82) | 85 / 103.5 / 125 / 4.3 | 89 / 117.3 / 158 / 9.5 |
| Right tower (x 0.65 to 1.0, y 0 to 0.55) | 47 / 70.1 / 121 / 6.7 | 38 / 55.5 / 76 / 4.4 |

Reading: sky and tower match the reference closely. The road and the streetcar are about 35 luma points brighter and less than half as saturated on the road. The far street is dimmer and greyer than the reference, which is the missing warm glow.

Positions measured by eye on the 1920x1080 frame and the reference: streetcar extent, tower axis, pod height, signal position (see audit items 4, 26, 28).
