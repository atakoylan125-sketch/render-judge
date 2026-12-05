# Render Judge report: Toronto streetcar at night in snowfall, round 1 (frame.png)

**Verdict:** FIX THEN SHIP. The composition, layering and camera match the reference closely, but every traffic signal near the camera is green where the brief and the reference demand red (so the "stopped at the red light" story and the red glow on the road are gone), only one frame was delivered so none of the motion and loop requirements can be verified, and the shading is flat enough that the streetcar and buildings read as painted boxes.

Inputs judged: `frame.png` (1920x1080, one frame), `brief.txt`, `reference.png` (2720x1536), `maker_report.txt`. No shader source (`scene.glsl`), no `frames/` folder and no `report_round1.md` are in the judging folder, so fixes name techniques and library functions, not source lines.

Process notes (deviations from the skill, stated plainly):
- Step 1 order: the maker's report text was printed in the same command as the brief, before I opened the image. The five sentences below were written from the image only, and every claim was afterwards checked against pixels, but the "look first" isolation was not clean.
- `measure.py` needs numpy, scipy and pillow, which no system Python on this machine has. I ran it through `uv run --offline` with already-cached packages (nothing downloaded). Numbers below come from that run.
- `motion.py` was not run: it needs at least 3 frames and only one exists.
- Inspection crops (normal, brightened x2.5, darkened x0.45) are in `judge_crops/` inside the run folder.

## What I see (before reading the maker's report)

1. A red-and-white articulated streetcar stands on the right half of a snowy city street at night, with a tall concrete tower with a lit disc-shaped pod rising left of centre behind it.
2. The camera is at street level on a corner, wide lens, tilted slightly up, so the buildings lean in and overhead wires cross the top of the frame in an X.
3. Light is even and fairly bright for night: white street lamps with star glints, a green traffic signal on an arm at left, glowing warm windows, white streetcar interior, and no area that falls to real darkness.
4. Materials are flat colour: the streetcar is plain red and grey panels, the brick is a fine regular grid, the glass tower is a dark blue grid with blocky lit rectangles, the ground is white snow with one dark mirror-like wet patch in the centre.
5. Round and oval snowflakes of several sizes cover the whole frame, and a grey-mauve haze swallows the far end of the street.

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Traffic signal on the left arm (lit lens at about x 485, y 508) | Its colour reflects as a vertical streak on the wet road below it and tints nearby flakes | missing (severe) | Lens is green, median RGB (0.65, 0.95, 0.87). On the road below, a green trace only appears in the x2.5 brightened crop, as noisy speckle near x 445, y 1000; at normal exposure nothing reads. Reference has a strong red streak on the road at about 32% of frame width | Make the signal red, then add its reflection: a vertical red streak under the lens on the wet asphalt, stretched by roughness, darker than the source |
| Streetcar stopped at the signal | A stopped streetcar implies a red signal facing it | missing (severe) | Both near signals (x 485, y 508 and x 180, y 730) are green while the streetcar stands still; distant signals at (365, 810), (455, 830), (600, 785) are red. The scene contradicts itself | Near signals red, as in the reference |
| Lit streetcar interior (window median 0.82, near-white) | Window light spills onto the snow and wet road beside the car and reflects in the wet patch | present, weak | Wet patch below the car shows red body and pale window reflections at x 650 to 1050, y 950 to 1070. No brighter light patch on the snow strip directly beside the car (y 930 to 960 is the same grey-white as snow far from it) | Add a soft light term from the window band onto the ground within about 3 m, inverse-square falloff |
| Streetcar headlights (x 1530 and 1585, y 885) | A light pool on the ground ahead of the nose, visible beams or a glow volume in falling snow | missing | Two small white discs with a tight halo; ground to the right of the nose (x 1600 to 1900, y 950 to 1060) is uniform grey-white 0.61 with no pool; no beam in the snow | Add a spot-light term on the ground ahead and a short forward-scattering cone (`phaseHG`, `beerTransmittance`) |
| Street lamps (7+ heads, x 300 to 420 and x 920, y 610) | Each lights the ground and wall near it; flakes brighten inside its cone | partly | Flake density jumps near the left lamps (88 blobs per 100x100 px vs 27 in dark sky), so the cone effect on snow is there. But the brick wall behind the lamp at (920, 610) shows no lit area and the ground under the lamps has no pools: the snow is one even tone from foreground to distance | Give each lamp a point-light term on ground and walls with inverse-square falloff |
| Warm shop windows, left (x 0 to 200, y 760 to 900) | Warm patch on the sidewalk in front | present, weak | Sidewalk at x 0 to 200, y 900 to 960 is slightly warm and darker than the snow; no clear window-shaped spill | Strengthen spill, keep it warm |
| Distant cars (x 390 and 470, y 885) | Headlight and tail-light streaks toward the camera on the wet road | missing | Road between cars and camera is white snow with dark ruts; no streaks. Reference shows long white and red streaks down the street | Wet the driving lanes and add streak reflections |
| Steady snowfall | Flakes at every depth, near ones larger and blurred; accumulation on up-facing surfaces; distance fades | partly | Sizes vary from 2 px dots to 40 px blurred ovals: present. Fade with distance: present. Accumulation: on wires, signal arm, curb and sills only (see audit item 28) | See fixes 5 and 6 |
| Snow intensity vs reference | Density should match "steady", as in the reference | partly | Dark-sky flake count is about 27 per 100x100 px against about 13 in the reference at the same frame scale; flakes are harder-edged and more opaque. Reads heavier and more "sprinkled on" than the reference | Halve mid-distance density, lower opacity of far layers |
| Wind | All loose things share one direction | not checkable | Flakes are near-vertical ovals in this frame; direction needs more frames | Deliver the 4 frames |
| Wet road | Reflections directly below their sources, darker than the source, stronger toward the horizon | partly | Streetcar red reflects directly below it: holds. The wet patch is a near-perfect dark mirror with a grainy stipple (x 330 to 480, y 950 to 1060) next to fully matte snow: two states, no slush in between | Roughness driven by `fbm`, three states: wet asphalt, grey slush, white snow |

## Physics and motion

Frames judged: 1 (no time step). motion.py region: not run, one frame only.

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Precipitation falls down, continuously, across the whole frame | not checkable | One frame. Flakes are present in every region of this frame, which says nothing about travel | Deliver the 4 required frames at 1/30 s steps; I will run `motion.py --dt 0.0333 --roi` on the sky |
| Fall speed (0.5 to 1.5 m/s) far larger than sway | not checkable | One frame | Same |
| Near particles faster on screen than far ones | not checkable | Size layering exists (2 px to about 40 px), speed layering unknown | Same |
| Particles pass behind near objects | unsure | Large flakes sit over the streetcar and right tower, which is right for near flakes; whether far, small flakes are hidden by the streetcar cannot be told from one frame. A debug view with only the far layer would settle it | Depth-test each layer against scene depth |
| Wind shared by all systems | not checkable | One frame | Same |
| Light sources light nearby surfaces | breaks | Lamp at (920, 610): wall behind stays dark; ground snow has no pools; headlights light nothing (see derived table) | Point/spot terms per lamp |
| Shadows and contact darkening | breaks | Streetcar sits on a dark slab with only a thin dark line under it; poles at x 205 and x 1760 meet the ground with no contact shadow; no cast shadows anywhere | `calcAO` on hits, soft contact shadow under the car and at pole bases |
| Light steady frame to frame | not checkable | One frame | Deliver frames |
| Reflections below source, stronger at grazing angles | partly | Vertical placement holds for the streetcar. No Fresnel gradient: the wet patch is equally mirror-like near and far, and the snow never becomes glossy toward the horizon | `fresnelSchlick` on the ground |
| Wet darkens, dry stays matte | partly | Two hard states only | See fix 4 |
| Atmosphere: far loses contrast, shifts to fog colour | holds | near/far contrast 2.10 (reference 2.33); far buildings at x 500 to 650 fade to mauve | none |
| Loop of 6 s has no seam | not checkable | Needs frames at t and t+6 s | Deliver a frame at iTime 2.0 and at 8.0; they must be identical |
| Streetcar stays stopped | not checkable | One frame | Same 4 frames |

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | Landscape 16:9 frame | Yes | Yes | - | ok | 1920x1080 |
| 2 | Street-level corner camera, normal-to-wide lens, slight upward tilt, as in the reference | Yes | Yes | - | ok | Signal lens at (0.25, 0.44) of frame vs (0.245, 0.48) in reference; tower axis at x 0.385 vs 0.38; streetcar spans x 0.35 to 0.83 in both; streetcar roofline slope -0.163 vs -0.167 |
| 3 | Foreground is wet, slushy asphalt | Yes | Partly | "Wet asphalt with reflections of the lights" | execution error | Wet asphalt only in one central patch (x 330 to 1100, y 930 to 1080); the rest is a clean white sheet (left foreground median 0.62, right 0.61). Road region brightness 0.461 vs 0.316 in the reference. No grey slush state |
| 4 | Tire tracks in the slush | Yes | Partly | - | execution error | Parallel dark ruts run through the snow toward the vanishing point (y 915 to 1000), reading as streetcar rails. No car tyre tracks crossing or curving at the corner as in the reference foreground |
| 5 | Snow along the sidewalk edges | Yes | Yes | "Snow settled along the curbs and sidewalks" | ok | White bank along the left curb, x 0 to 330, y 900 to 1080 |
| 6 | Red traffic-light glow reflected on the wet road | Yes | No | - | execution error | No red signal near the camera exists. The only red on the road is the streetcar body reflection (x 650 to 1000). Brightened crop shows a faint green speckle at x 445, y 1000 instead |
| 7 | Red-and-white low-floor articulated streetcar, three sections, right half of frame | Yes | Yes | "red-and-white, three-section low-floor streetcar on the right half" | ok | Articulation joints at x 805 and x 1055 give three sections; body spans x 665 to 1600, like the reference |
| 8 | Streetcar stopped at the red light | Yes | No | "A traffic light on the left pole, showing green" | execution error | Lens median RGB (0.65, 0.95, 0.87): green. The maker reported green truthfully; it contradicts the brief and the reference |
| 9 | Lit interior with seated passengers as silhouettes | Yes | Yes | "lit interior and passengers" | ok | Six dark head-and-shoulder shapes in the windows at x 715 to 1100, y 800 to 860 |
| 10 | Headlights glowing | Yes | Yes | - | ok | Two white discs at (1530, 885) and (1585, 885) plus an amber bar |
| 11 | Front destination sign glowing | Yes | Yes | - | ok | Five yellow blocks at x 1440 to 1535, y 690 to 712 above the windshield; a second amber sign in the side window at x 1140 to 1200, y 762 |
| 12 | Pantograph touching the overhead wire | Yes | Unsure | - | not readable | A thin grey folded arm and collector bar exist at about x 830 to 880, y 630 to 700 (clear in the 2x crop and brightened crop). At normal size it vanishes against the building and lamp glare. Whether it touches a wire cannot be told; a crop with the building hidden would settle it |
| 13 | Overhead wires and hangers crossing the upper frame diagonally | Yes | Yes | "Overhead trolley wires crossing the frame" | ok | Two main wires form an X at about (780, 150); small hanger ticks along them; more spans lower down |
| 14 | Thin lines of snow resting on top of the wires | Yes | Yes | - | ok | White upper edge on the two main crossing wires, dark underside (wires crop). Lower, thinner wires carry none |
| 15 | Left brick corner building with warm lit shop windows | Yes | Yes | "brick corner building on the left with warm lit windows" | ok | Brick facade x 0 to 220, warm shopfront x 0 to 200, y 760 to 900, one warm upper window at (85, 590) |
| 16 | Utility pole with traffic-light arm showing red | Yes | No | "showing green" | execution error | Pole at x 205 to 270, arm to x 490, yellow housing: all there. Lit lens is the bottom one, green. Second signal on the pole at (180, 730) also green |
| 17 | Street lamps receding down the street | Yes | Yes | "Warm street lamps along the street" | ok | Seven or more lamp heads shrinking from (410, 562) to (380, 830). They are near-neutral white, median RGB (0.94, 0.93, 0.91), not warm; the brief did not ask for warm |
| 18 | Street vanishing left-centre with distant car headlights | Yes | Yes | "Distant cars with headlights at the far end" | ok | Headlight pair at (430 to 445, 885); two cars with red tail lights at x 390 and x 470 |
| 19 | Distant red traffic lights | Yes | Yes | - | ok | Red points with halo at (365, 810), (455, 830), (600, 785) |
| 20 | Bare trees fading into snowy haze | Yes | Partly | - | execution error | A bluish bundle of thin lines at x 300 to 340, y 740 to 880 can pass for one tree. The object right of the streetcar nose (x 1590 to 1650, y 700 to 800) is a fan of straight grey rods and does not read as a tree. No row of trees fading down the street |
| 21 | Dark glass residential tower on the right with balconies and irregular lit windows | Yes | Yes | "dark glass residential tower on the right" | ok | Tower x 1240 to 1920 with projecting balcony slabs on its left edge and about 25 lit panes in no regular pattern. The lit panes are coarse blocky rectangles (see realism 3) |
| 22 | Low brick building behind the streetcar | Yes | Yes | - | ok | x 1400 to 1920, y 580 to 950, lit windows, two round signs on a pole in front |
| 23 | Construction crane behind it | Yes | Yes | "construction crane behind the low brick building, to the right of the tower" | ok | Lattice jib from (850, 500) to (972, 322) with a red tip light. Faint, lower contrast than in the reference, but readable at normal size |
| 24 | CN Tower left of centre, rising above everything, main pod lit | Yes | Yes | "CN Tower rising between the buildings in the centre, with a lit observation pod" | ok | Axis at x 740 (0.385 of width), tip at y 32, pod lit white from below. The maker's word "centre" is loose; the placement is correct for the brief |
| 25 | CN Tower real proportions (553 m, pod 336 to 356 m, SkyPod 447 m, antenna from 457 m) | Yes | Partly | - | execution error | Heights hold: (tip to SkyPod)/(SkyPod to pod) = (172-32)/(318-172) = 0.96 in the frame, 0.94 in the reference, 1.05 in reality before perspective. Shape does not: the pod is a thin disc, height/width about 0.54 (60 px by 112 px) against about 1.0 in the reference, where a domed upper pod sits on a white ring. The stepped upper levels and the cluster at the antenna base are missing; the shaft is a plain cone with one light strip |
| 26 | Deep blue night sky with faint warm city glow near the horizon | Yes | Yes | - | ok | Sky top median (0.18, 0.23, 0.34) vs reference (0.17, 0.25, 0.37). Haze at the street end (0.39, 0.37, 0.40), red/blue 0.98, against 0.54 at the top: a neutral-warm lift, slightly greyer than the reference (0.46, 0.41, 0.45) |
| 27 | Snow present across the whole frame | Yes | Yes | "Steady snowfall across the whole frame" | ok | Flakes in every region of this frame. Presence only; whether it falls is item 29 |
| 28 | Snow settles where real snow would | Yes | Partly | "Snow settled along the curbs and sidewalks" | execution error | Present on wires, the signal arm top, curbs, window sills. Missing on the roof edge of the low brick building (x 1400 to 1900, y 580 to 640 is a dark line; the reference has a white one), on balcony slabs, pole tops, the distant car roofs. Streetcar roof: unsure, its top is light grey with no distinct snow layer |
| 29 | Motion in real time, seamless 6 s loop, streetcar stays stopped | Yes | Unsure | - | not checkable | One frame. Needs the four frames plus a frame at iTime 8.0 |
| 30 | Deliverable: bundled shader as scene.glsl | Yes | Unsure | "Delivered scene.glsl" | not checkable | No scene.glsl in the judging folder; I cannot confirm or deny it |
| 31 | Deliverable: four 1920x1080 frames at iTime 2.0, +1/30, +2/30, +3/30 | Yes | No | "a still at iTime 2.0" | execution error | Maker's own report says one still. One frame present |
| 32 | Deliverable: short report of what was built | Yes | Yes | - | ok | maker_report.txt lists 13 built items |

Not checkable from an image: use of the shader-art-coding skill, its library and `glsl_tools.py`.

Claims with no matching brief item: "Soft fog in the distance" is true (far buildings fade to mauve). "Warm street lamps" is loose: the lamps are near-neutral white.

Summary: 32 items, 20 ok, 9 execution errors, 0 false claims, 0 prompt errors, 1 not readable, 2 not checkable.

Anti-leniency check: no item was passed on the maker's word; each "ok" has a pixel location. The maker's report is honest about the two biggest misses (green signal, single still), which is why they are execution errors and not false claims. It is silent on the pantograph, tire tracks, trees, red road glow, snow on roofs, loop and tower proportions.

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | severe | Whole frame; clearest on the streetcar body, the left brick wall and the ground | Every surface sits at one even level. `pct_near_black` is 0.0 and p5 is 0.124 (reference 0.084). Lamps and headlights glow but light nothing; no cast shadows; no contact darkening under the streetcar or at pole bases; the left brick wall is one flat red-brown from top to bottom with no falloff from the shop light |
| 2. Materials | severe | Streetcar, windshield, right tower, ground | Streetcar paint is flat red (0.56, 0.30, 0.31) and flat grey with one soft highlight band on the roof edge; no clear-coat reflection of lamps or sky. The windshield is a milky grey gradient (median 0.47), reading as frosted plastic, not dark glass. Tower glass shows no reflections of the sky or street. Ground has two states only: matte white and black mirror |
| 3. Micro detail and edges | present | Streetcar, right tower windows, brick | Streetcar has no door seams with depth, no wheels or bogies, no mirrors, no wipers; it ends in a dark slab. Lit tower windows are blocky mosaics of 3 or 4 flat rectangles. Brick is a uniform fine grid with no variation. Edges are razor sharp and catch no light |
| 4. Scale and proportion | present | CN Tower pod at (740, 320) | Heights are right; the pod is too flat (0.54 vs about 1.0 height/width in the reference) and reads as a saucer. Streetcar length to front height is 3.0 against 2.9 in the reference: fine |
| 5. Camera | present | Whole frame | Camera position and lens are right. No grain, no vignette, no depth of field, exposure set so nothing is dark. Lamp star glints are a good touch. Mean brightness 0.329 vs 0.262 in the reference; p95 0.727 vs 0.54 |
| 6. Atmosphere and depth | clear | Street end, x 300 to 660, y 700 to 900 | Distance haze separates layers; near/far contrast 2.10 vs 2.33; far blue/red 1.51 vs 1.82, slightly less cool than the reference |
| 7. Color and tone | present | Streetcar interior, ground snow | Interior is flat near-white (0.82, 0.82, 0.81) where the reference is warm (0.65, 0.62, 0.55) with visible seats and poles. Snow is neutral grey-white with no warm tint from city light. Colorfulness 0.102 vs 0.128. The one saturated accent that should be red is green |
| 8. Motion and physics | not checkable | - | One frame. Cannot be marked clear |

Why it reads as clay, in one line: emissive shapes on evenly lit flat-colour boxes, with no shadow, no contact darkening and no surface response to the lights that are in the scene.

## Fixes, in order of impact

1. **Deliver the four frames** in **frames/round2_f0..f3.png** at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30, plus one extra frame at iTime 8.0. Next render should show: flakes displaced downward by a small, depth-dependent amount between frames (near flakes more pixels than far ones), streetcar pixels unchanged, and the 8.0 frame identical to the 2.0 frame. Build the fall as a scrolled particle coordinate with fallSpeed x 6 s equal to a whole number of cells per layer, ids wrapped with mod.
2. **Make the near traffic signals red** in **the left pole arm (lens at about 485, 470 for the top lamp) and the pole-mounted signal at (180, 690)**: light the top lens, not the bottom one, colour about (1.0, 0.15, 0.1), with a red halo. Next render should show: red top lens on both, green nowhere near the camera.
3. **Add the red signal reflection on the road** in **the wet asphalt below the arm signal, around x 440 to 520, y 930 to 1080**: a vertical red streak, wider and broken toward the camera, darker than the lens, plus a faint red tint on flakes within a metre of the lens. Next render should show: a red streak a viewer sees at normal size, as at 32% width in the reference.
4. **Rebuild the ground as three states** in **the whole road, y 900 to 1080**: wet dark asphalt in the driving lanes, grey slush ridges between tyre paths, white snow only at the curbs and between the rails. Drive the mask and roughness with `fbm` at two scales, reflectance with `fresnelSchlick`. Add two pairs of car tyre tracks curving through the corner. Next render should show: road region brightness near 0.32 (now 0.46), long white and red streaks from the distant cars and lamps running toward the camera.
5. **Make lights light things** in **every lamp, the streetcar windows and headlights**: add a point or spot term with inverse-square falloff on ground and walls for each emissive source; a warm-white pool under each lamp, a window-band spill beside the streetcar, a headlight pool right of the nose with a short visible cone in the snow. Lower ambient so unlit walls fall toward 0.05 to 0.08. Next render should show: `pct_near_black` above 0, p5 near 0.08, visible pools on the ground under lamps.
6. **Add contact darkening and shadows** in **under the streetcar, at pole bases, under balcony slabs and sills**: `calcAO` into ambient only, a soft shadow under the car body, and show bogies or at least dark wheel arches instead of the slab. Next render should show: the streetcar sitting on the rails with a dark gradient under it.
7. **Fix streetcar materials** in **the body, windshield and interior**: clear-coat on the red and white paint reflecting lamps and sky (`specularGGX`, `fresnelSchlick`); windshield as dark glass with a reflection of the sky and street and the driver dimly inside, not a grey gradient; interior warm (about 0.65, 0.62, 0.55) with seats, poles and ceiling light strips so it is not one white card. Next render should show: streetcar region brightness near 0.32 (now 0.49) with highlights where lamps reflect.
8. **Make the pantograph readable and touching** in **the roof of the rear section, about x 830 to 880, y 630 to 700**: thicken the arms to about 2 px at this distance, give them a rim highlight from the lamp, and end the collector bar exactly on a contact wire that continues both ways. Next render should show: the folded arm visible at normal size against the building, bar on the wire.
9. **Reshape the CN Tower pod** in **the pod at (740, 320)**: stack a domed upper pod (the levels up to about 356 m) over the white radome ring, height/width near 0.9 to 1.0 in this view, add the stepped section and equipment cluster below the antenna base at 447 to 457 m, and three shaft ribs instead of a cone. Use `opRevolve` on a measured profile. Next render should show: pod height/width above 0.85 in a crop, silhouette matching reference.
10. **Settle snow on every up-facing surface** in **the low brick building roof edge (x 1400 to 1900, y 580 to 640), balcony slabs, pole tops, car roofs, streetcar roof**: mask by normal.y with `fbm` break-up. Next render should show: a white line along the brick roof edge as in the reference.
11. **Replace the rod trees** in **right of the streetcar nose (x 1590 to 1650, y 700 to 800) and along the left sidewalk**: branching bare trees with tapering limbs, snow on branch tops, fading with distance down the left side. Next render should show: tree shapes a viewer names as trees.
12. **Thin the snowfall and soften it** in **all flake layers**: about half the mid-distance count, lower opacity for far layers, keep the bright boost inside lamp cones. Next render should show: about 13 flakes per 100x100 px in dark sky (now about 27).
13. **Finish the image** in **the final colour stage**: lower exposure about a third of a stop, add `vignette`, `filmGrain`, `ditherTPDF`, break up the lit tower windows into curtains and furniture shapes instead of flat blocks. Next render should show: frame mean near 0.26 (now 0.33).

## Version comparison (if two versions)

Not applicable: one version.

## Taste notes (not part of the brief)

- The star glints on the street lamps suit the scene and are worth keeping.
- The amber bar beside the headlights is a nice read of the real vehicle's marker lights.

## Measurements

From `measure.py frame.png --ref reference.png` (all images resized to 960 px wide by the script).

| Measure | frame.png | reference.png |
|---|---|---|
| tone mean | 0.329 | 0.262 |
| tone p5 | 0.124 | 0.084 |
| tone p95 | 0.727 | 0.540 |
| dynamic range | 0.754 | 0.704 |
| pct near black | 0.00 | 0.01 |
| pct clipped | 0.02 | 0.09 |
| laplacian var x1e4 | 50.25 | 37.82 |
| pct flat tiles | 10.9 | 18.0 |
| near/far contrast | 2.10 | 2.33 |
| blue/red near | 0.91 | 0.81 |
| blue/red far | 1.51 | 1.82 |
| lower-half lines horizontal / diagonal / vertical % | 48.2 / 29.2 / 22.6 | 34.2 / 35.0 / 30.8 |
| colorfulness | 0.102 | 0.128 |
| region tower (0.33-0.45, 0-0.65) brightness / contrast | 0.323 / 0.103 | 0.329 / 0.087 |
| region streetcar (0.34-0.84, 0.60-0.92) brightness / contrast | 0.486 / 0.204 | 0.322 / 0.201 |
| region road (0-1, 0.84-1) brightness / contrast | 0.461 / 0.198 | 0.316 / 0.161 |
| region sky (0.2-0.62, 0-0.4) brightness / flat tiles % | 0.281 / 40.0 | 0.280 / 62.2 |
| region left building brightness / contrast | 0.247 / 0.146 | 0.200 / 0.144 |
| region right tower brightness / contrast | 0.246 / 0.138 | 0.181 / 0.090 |
| region signal brightness | 0.432 | 0.333 |

Extra samples (my own script, `judge_crops/sample.py`, full-resolution pixels):

| Sample | frame.png | reference.png |
|---|---|---|
| Near signal lit lens, median RGB | (0.65, 0.95, 0.87) green | red |
| Sky top, median RGB | (0.18, 0.23, 0.34) | (0.17, 0.25, 0.37) |
| Haze at street end, median RGB | (0.39, 0.37, 0.40) | (0.46, 0.41, 0.45) |
| Left foreground ground, median RGB | (0.63, 0.62, 0.60) | (0.23, 0.19, 0.18) |
| Wet road centre, median RGB | (0.26, 0.24, 0.27) | (0.31, 0.23, 0.23) |
| Streetcar window interior, median RGB | (0.82, 0.82, 0.81) | (0.65, 0.62, 0.55) |
| Flakes per 100x100 px, dark sky, at 1920-wide scale | about 27 | about 13 |
| Flakes per 100x100 px near left lamps (frame) | about 88 | - |
| CN Tower (tip to SkyPod)/(SkyPod to pod) | 0.96 | 0.94 |
| CN Tower pod height/width | about 0.54 | about 1.0 |
