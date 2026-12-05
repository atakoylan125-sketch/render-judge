# Render Judge report: Toronto streetcar, night snowfall, round 1 (frame.png)

**Verdict:** FIX THEN SHIP. The camera, layering, streetcar and CN Tower match the reference closely, but the overhead wires the maker claims are not in the frame, the traffic light is green where the brief asks for red, the round is missing three of its four frames so no motion or loop could be judged, and the picture reads as a clean toy model rather than a wet snowy street.

Inputs judged: `frame.png` (1920x1080, one still), `brief.txt`, `reference.png` (2720x1536), `maker_report.txt`.
Not in the judge folder: `scene.glsl`, the `frames/` folder, `report_round1.md`. Fixes below therefore name techniques, not source lines.
Tooling note: the default `python3` has no numpy/scipy/pillow. `measure.py` was run unchanged through `uv run --offline --with numpy --with scipy --with pillow` (cached packages, nothing downloaded). `motion.py` was not run: it refuses fewer than 2 frames, and only one exists.
Evidence crops are in `judge_work/` (plain, brightened x2.5 to x3.5, and auto-contrast).

## What I see (before reading the maker's report)
1. Subject: a red-and-white articulated streetcar standing on the right half of a snowy city street at night, with the CN Tower rising left of centre behind it.
2. Framing: street-level, normal-to-wide lens tilted slightly up, the street vanishing at lower left-centre, a brick corner building at the left edge and a glass tower filling the upper right.
3. Light: cool white street lamps with star flares, warm cream windows, a bright green traffic light on the left pole arm and a second green head lower on the pole, white headlights on the streetcar, and a soft lit tower pod.
4. Materials: flat-shaded and clean. The streetcar is plain red and grey panels, its windows are blank white cards with brown blob figures, the glass tower is a grid of flat blue panels with identical cream rectangles; only the brick walls carry a texture.
5. Atmosphere: deep blue sky, grey haze thickening down the street, oval snowflakes in several sizes over the whole frame, patchy white snow on the ground with one dark reflecting puddle in the lower centre. The upper sky is empty: no wires cross it.

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Streetcar, lit interior | Window light falls as bright patches on the snow and road beside the car | missing | Strip directly beside the car body (x 900-1300, y 955-985 px) is neutral grey 0.47/0.46/0.46, no warm or brighter patches opposite the windows; a dark band runs under the whole car instead | Add a soft rectangular light term on the ground under each window bay, about 2 m wide, fading over 3 m |
| Streetcar, lit interior | Its lit side reflects in the wet road, vertically below it | present | Lower centre, x 800-1300, y 990-1060: red and white smeared reflection under the car, broken by snow patches | none |
| Streetcar headlights | Visible beams in falling snow and a bright pool on the road ahead | missing | Lower right, ahead of the nose (x 1620-1900, y 930-1000): ground is 0.39, darker than the ground beside the car (0.47); only round glow blobs at the lamps | Add a forward cone: brighten ground and flakes inside it, inverse-square falloff |
| Traffic light (green in this frame) | Its colour spills on the pole arm, tints nearby flakes and reflects in the wet road below it | partly | Green halo around the head at (487,497); a faint green streak in the puddle at x 440-480, y 900-960, correctly below the source. It is the wrong colour: the brief asks for red | See fix 2 |
| Street lamps | Each lamp lights the ground and wall beneath it and brightens flakes in its cone | partly | Flakes are denser and brighter around the lamps at (410,565) and (920,612); white streaks in the puddle at x 360-380 sit below the lamp row. No visible pool of light on the sidewalk or on the brick wall next to the lamp at (920,612) | Add a point-light term per lamp on ground and adjacent walls |
| Shop windows, left building | Warm patch on the sidewalk in front | present | Lower left sidewalk is warm tan (left kerb snow 0.485/0.458/0.428, red above blue) | none |
| Lit apartment windows | A visible interior or at least variation behind the glass | missing | Upper right: every lit window is the same flat cream rectangle, same brightness, no curtains, no cool ones | Per-window hash for brightness, tint (some cool), partial blinds |
| Pantograph raised | It must end on an overhead wire | missing | Above the rear section at about (870,640): the arm and collector head stand in empty air; no line touches them (crop `panto.png`) | Add the contact wire first, then set pantograph height to meet it |
| Steady snowfall | Snow rests on every up-facing surface: car roof, flat roofs, sills, signal heads, pole arm, crane jib, wires | partly | Present on kerbs, sidewalks, road, balcony slab edges (thin white lines, upper right). Missing on the low brick building roof at right (grey edge), the signal heads and arm, the crane; car roof is unsure (grey cap on roof boxes, not clearly snow); wires do not exist | Add a snow cap wherever the surface normal points up, thickness by noise |
| Vehicles and people on a snowy street | Tyre ruts, dirty slush where traffic passes | missing | Road shows two pairs of dark rail lines and one puddle; no wheel ruts, no grey slush bands anywhere on the carriageway | Two darker wet ruts per lane following the street direction, slush ridges between |
| Light snow intensity | Distance stays visible but softens; far lights soften | present | Street end: lamps shrink into soft dots, buildings fade to grey; far region contrast 0.087 against near 0.199 | none |
| Wind | All flakes share one lean | not checkable | Flakes in the still are near-vertical ovals; direction over time needs frames | Supply the 4 frames |

## Physics and motion
Frames judged: 1 (iTime 2.0 by the maker's account). Time step: none. motion.py region: not run, a single frame cannot show motion.

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Precipitation falls down, continuously, across the whole frame | not checkable | Still shows flakes in every part of the frame; whether they travel or jitter in cells needs the 4 frames at 1/30 s | Deliver f0 to f3 |
| Fall speed about 0.5 to 1.5 m/s, larger than sway | not checkable | Scale for the next run: the streetcar (about 30 m long) spans about 940 px, so roughly 30 px per metre at its distance; 1 m/s is about 1 px per 1/30 s frame there | Run `motion.py --dt 0.0333 --px-per-m 30` on the sky region |
| Near flakes larger, blurrier, faster on screen than far ones | partly (size only) | Size and blur layers exist: a large soft flake at (475,95), small sharp ones everywhere. Speed by depth needs frames | Deliver frames |
| Particles pass behind near objects | unsure | Small far-looking flakes are drawn over the near left pole and the near building face at the left edge; a depth debug view or frames would settle it | Compare each snow layer's distance with scene depth |
| Lights light nearby surfaces | breaks (partly) | Headlights and street lamps glow in the air; ground ahead of the nose is darker (0.39) than beside the car (0.47) | See fixes 4 and 5 |
| Contact darkening | holds | Dark band under the streetcar skirt, poles meet the sidewalk without floating | none |
| Light steady frame to frame | not checkable | needs frames | Deliver frames |
| Particles brighter in light cones | holds | Denser, brighter flakes around the lamps at (410,565), (395,695) and (920,612) than against the dark tower face | none |
| Reflection sits below its source | holds | Green streak under the signal, red/white under the streetcar, white under the lamp row | none |
| Fresnel, wet versus dry | partly | The puddle mirrors at mid distance, but the near foreground (bottom 80 px) is mostly matte white patches; the reference foreground is dark wet asphalt with long streaks | See fix 3 |
| Atmosphere with distance | holds | near/far contrast 2.29 (reference 2.33); far region bluer, blue/red 1.54 against 0.91 near | none |
| Loop of 6 s has no seam | not checkable | Needs frames at t and t+6 s | Deliver a frame pair 6 s apart and run `motion.py --loop` |
| Streetcar stays stopped | not checkable | Needs frames | Deliver frames |

Weather profile lines (night city + snow + reflections) are folded into the two tables above. Not yet covered there: sky glow is present but neutral, not warm (horizon haze 0.385/0.401/0.429, blue above red); stars are correctly absent; light colours stay separate (cool lamps, warm windows, green and red signals); the frame is lighter than a night street should be against this reference (mean 0.327 against 0.262).

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | Camera at street level, normal-to-wide lens, slight upward tilt, composition as the reference | Yes | Yes | not stated | ok | Streetcar occupies x 0.35-0.84, y 0.61-0.90 (reference 0.35-0.83, 0.62-0.91); tower axis at x 0.39 (reference 0.38); tower tip at 3% of height (reference 2%) |
| 2 | Landscape 16:9 | Yes | Yes | not stated | ok | 1920x1080 |
| 3 | Foreground is wet, slushy asphalt | Yes | Partly | "Wet asphalt with reflections of the lights" | execution error | One mirror puddle in the lower centre; the rest of the foreground is matte white patches. Road region brightness 0.471 against 0.316 in the reference |
| 4 | Tyre tracks in the foreground | Yes | No | not claimed | execution error | Only rail lines and a puddle on the road; no ruts in plain or brightened crop (`road_plain.png`, `road_bright.png`) |
| 5 | Snow along the sidewalk edges | Yes | Yes | "Snow settled along the curbs and sidewalks" | ok | White band on the left kerb from (330,905) to the bottom edge |
| 6 | Red traffic-light glow reflected on the wet road | Yes | No | not claimed | execution error | The streak under the signal is green (x 440-480, y 900-960). The only red on the road is the streetcar's own reflection |
| 7 | Red-and-white low-floor streetcar, three sections, right half | Yes | Yes | "three-section low-floor streetcar on the right half" | ok | Two articulation joints at x about 805 and 1055 give three sections; red roof band and skirt, white-grey body |
| 8 | Streetcar stopped at the red light | Yes | No | signal reported green | execution error | The signal it faces shows green, so a standing car has no reason to stand. Standing still itself is not checkable from one frame |
| 9 | Lit interior with seated passengers as silhouettes | Yes | Yes | "lit interior and passengers" | ok | Six dark head-and-shoulder shapes in the side windows, one in the windscreen. The interior is a blank white card (see realism) |
| 10 | Headlights glowing | Yes | Yes | not stated | ok | Two white lamps with bloom at (1530,885) and (1583,883) |
| 11 | Front destination sign glowing | Yes | Yes | not stated | ok | Row of yellow blocks above the windscreen at (1440-1530, 690-705) |
| 12 | Pantograph touching the overhead wire | Yes | No | not claimed | execution error | Pantograph is raised at about (870,640) and ends in empty air |
| 13 | Overhead wires and hangers crossing the upper frame diagonally | Yes | No | "Overhead trolley wires crossing the frame above the street" | **false claim** | Sky between the buildings (x 340-1260, y 0-420) checked plain, brightened x3.5 and auto-contrast: only flakes, tower and crane, not one line. The reference has six or more wires and two hanger junctions there |
| 14 | Thin lines of snow on top of the wires | Yes | No | not claimed | execution error | No wires to carry it |
| 15 | Brick corner building at left with warm lit shop windows | Yes | Yes | "brick corner building on the left with warm lit windows" | ok | Brick texture and warm storefront at x 0-200, y 740-920 |
| 16 | Utility pole with a traffic-light arm showing red | Yes | No | "A traffic light on the left pole, showing green" | execution error | Bottom lamp of the head at (487,497) is lit green; second head at (182,712) also green. The maker reported the colour truthfully and still did not follow the brief |
| 17 | Street lamps receding down the street | Yes | Yes | "Warm street lamps along the street" | ok | Six lamps shrinking from (410,565) to (380,830). They are cool white, not warm as the report says; the brief sets no lamp colour |
| 18 | Street vanishes toward left-centre with distant car headlights | Yes | Yes | "Distant cars with headlights" | ok | Two cars at (392,882) and (478,880) showing tail lights, one headlight pair between them at about (425,880) |
| 19 | Distant red traffic lights | Yes | Yes | not stated | ok | Red dots at (603,783), (458,830), (365,790) |
| 20 | Bare trees fading into snowy haze | Yes | Partly | not claimed | not readable | Thin blue-grey branch lines at x 290-330, y 770-850 and right of the car nose at x 1590-1640; clear in the 3x crop `left_low.png`, lost at normal size |
| 21 | Dark glass residential tower at right with balconies and irregular lit windows | Yes | Yes | "dark glass residential tower on the right" | ok | Balcony slabs step up the left edge of the tower; about 20 lit windows in an irregular pattern |
| 22 | Low brick building behind the streetcar | Yes | Yes | implied in item 10 of the report | ok | Brick block at x 1400-1920, y 580-940 |
| 23 | Construction crane behind it | Yes | Yes | "construction crane ... to the right of the tower" | ok | Lattice jib from (800,490) to (975,320) with a red tip light |
| 24 | CN Tower left of centre, above everything, main pod lit | Yes | Yes | "in the centre, with a lit observation pod" | ok | Axis at x 0.39; pod is the brightest object in the sky with a row of point lights on its rim |
| 25 | CN Tower real proportions (pod 336-356 m, SkyPod 447 m, antenna from 457 m, top 553 m) | Yes | Yes, within about 5% | not stated | ok | Tip y 34, SkyPod y 175, pod centre y 322. With the base on the street horizon (y about 885): pod at 0.66 of height (real 0.61-0.64), SkyPod at 0.83 (real 0.81). The base is hidden, so this carries a few percent of doubt; a render without the foreground buildings would settle it |
| 26 | Deep blue night sky | Yes | Yes | not stated | ok | Upper sky 0.19/0.24/0.34 |
| 27 | Faint warm city glow near the horizon | Yes | Partly | "Soft fog in the distance" | execution error | The horizon glow exists but is neutral grey-blue (0.385/0.401/0.429), not warm |
| 28 | Snow across the whole frame | Yes | Yes (in the still) | "Steady snowfall across the whole frame" | ok | Flakes in all four quadrants and over the streetcar |
| 29 | Snow settles where real snow would | Yes | Partly | "Snow settled along the curbs and sidewalks" | execution error | Ground, kerbs and balcony edges only; nothing on the low roof, signal heads, pole arm, crane, wires; car roof unsure |
| 30 | Motion in real time, seamless 6 s loop | Yes | Unsure | not stated | not checkable | One frame |
| 31 | Streetcar stays stopped | Yes | Unsure | not stated | not checkable | One frame |
| 32 | Four 1920x1080 frames at iTime 2.0, +1/30, +2/30, +3/30 | Yes | No | "a still at iTime 2.0" | execution error | One frame supplied; the maker's report itself says one still |
| 33 | scene.glsl bundled and checked with the library tools | Yes | Unsure | "Delivered scene.glsl" | not checkable | The file is not in the judge folder |

Summary: 33 items, 18 ok, 10 execution errors, 1 false claim, 0 prompt errors, 1 not readable, 3 not checkable.
Items 6, 8 and 16 share one cause (signal colour). Items 12, 13 and 14 share one cause (no wires).
Anti-leniency pass: items 9, 11 and 20 were re-checked in crops after the first pass; 9 and 11 hold, 20 was downgraded to not readable.

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | present | Streetcar, ground around it, brick wall by the lamp at (920,612) | Headlights, lamps and car windows are emission painted on: they glow but do not light the road or walls. The scene is over-filled: mean 0.327 against 0.262, streetcar region 0.488 against 0.322, p5 0.124 against 0.084, so nothing drops into real night shadow |
| 2. Materials | severe | Streetcar body and windows; glass tower | Streetcar is one flat red and one flat grey with no clear-coat reflection, panel seams, dirt or wet shine; its windows are opaque white cards. Tower glass shows no reflection of the street or sky, lit windows are identical cream rectangles |
| 3. Micro detail and edges | present | Streetcar nose, kerb, building corners | Hard unbevelled edges, no door seals, handles, wipers or lamps housings; the kerb is a clean extruded block. Brick is the one surface with texture |
| 4. Scale and proportion | clear | CN Tower, streetcar, storefront | Tower ratios within about 5% of the real ones; car, doors, figures and storeys agree with each other |
| 5. Camera | present | Whole frame | Composition and lens match the reference. No grain, everything in focus; lamp bloom and star flares are there. Lower-half edge energy is 48% horizontal against 34% in the reference because the diagonal road markings, tracks and wires are missing |
| 6. Atmosphere and depth | clear | Street end, tower | Haze separates the layers (near/far contrast 2.29, reference 2.33); the tower stays readable. Haze colour is neutral where the brief wants a warm tint |
| 7. Color and tone | present | Ground, streetcar side, windows | Too light and too white: road 0.471 against 0.316, p95 0.726 against 0.54. Snow, car body and window cards all sit at the same pale grey, so the car does not separate from the ground. Colorfulness 0.103 against 0.128 |
| 8. Motion and physics | not checkable | n/a | One frame. Never clear from a still |

Why it reads as a toy model: flat single-colour materials on the hero object, lights that do not light, and an exposure that leaves no darkness. The geometry and camera are already right.

## Fixes, in order of impact
1. **Deliver the four frames** for **the whole round**: render iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30 to `frames/round1_f0.png` to `f3.png`, plus one extra pair at t and t+6.0 for the loop. Next round should show: `motion.py --dt 0.0333` reports downward motion with near flakes faster than far ones, and `--loop` reports no seam.
2. **Turn the signals red** on **the left pole arm head (487,497) and the lower head (182,712)**: light the top lamp red, darken the bottom one, and swap the halo and road streak to red. Next render should show: a red top lamp, a red halo on the arm and nearby flakes, and a red vertical streak in the wet road at x about 440-520 reaching toward the bottom edge, as in the reference.
3. **Add the overhead wires** across **the upper frame, x 0 to 1920, y 0 to 650**: at least two contact wires following the tracks, diagonal span wires from the left pole to the right side, hanger junctions where they cross, each as a filtered thin line (capsule SDF or `filteredStripes`-style analytic line, about 1.5 to 3 px wide, darker than the sky), with a 1 px light cap on the upper side for the resting snow, broken by noise. Then raise or lower the pantograph head at (870,640) so it meets the contact wire. Next render should show: dark lines readable at normal size against the blue sky, white on their top edge, and the pantograph ending on one of them.
4. **Make the lights light** around **the streetcar and lamps**: window-light patches on the ground beside the car, a headlight cone with a pool on the road ahead of the nose and brighter flakes inside it, a point-light term per street lamp on ground and adjacent wall with inverse-square falloff. Next render should show: ground ahead of the nose brighter than beside the car (now 0.39 against 0.47), and a visible warm patch under each window bay.
5. **Rebuild the road surface** in **the bottom 20% of the frame**: dark wet asphalt as the base, two wet tyre ruts per lane running toward the vanishing point, grey slush ridges between them, snow kept to the kerbs and the track bed; roughness low in the ruts and high on slush (`fbm` at two scales), Fresnel so reflections strengthen toward the horizon. Next render should show: road region brightness near 0.32, visible ruts, and long vertical streaks under the signal, lamps and streetcar.
6. **Lower the exposure and fill** for **the whole frame**: one exposure constant, less ambient. Next render should show: mean near 0.26, p5 near 0.08, streetcar region near 0.32, and the car body clearly darker than the lit window strip.
7. **Give the streetcar real materials** on **the body and windows**: clear-coat reflection with `fresnelSchlick` on the red and white paint, panel and door seams (`opEngrave`), bevelled edges (`sdRoundBox`), a thin snow cap on the roof, wet streaks low on the skirt; replace the white window cards with a visible interior (seats, poles, ceiling light strips) behind dark-tinted glass. Next render should show: highlights from the street lamps running along the roof edge and side, and seat backs visible behind the passengers.
8. **Vary the tower and brick-building windows** at **upper right and centre right**: per-window hash for brightness, warm or cool tint, partial blinds; glass reflecting the sky gradient with `fresnelDielectric`. Next render should show: no two neighbouring lit windows identical.
9. **Finish the snow settling** on **the low brick roof, signal heads, pole arm, crane jib, sills**: cap where the normal points up. Next render should show: a white top edge on each of these.
10. **Make the trees readable and warm the horizon** at **x 290-330 and x 1590-1640, and the haze band at y 600-750**: thicker trunks with snow on the branch tops; tint the low haze slightly warm (red above blue). Next render should show: trees visible at normal size; horizon haze with red channel above blue.

## Version comparison (if two versions)
Not applicable: one version.

## Taste notes (not part of the brief)
- The star flares on the street lamps are stronger than the lens in the reference would give; smaller would sit better.
- The green dot inside the streetcar's front side window at about (1075,770) reads as a stray artefact.

## Measurements
measure.py, frame value with the reference value in brackets.

| Metric | frame.png | reference.png |
|---|---|---|
| tone mean | 0.327 | 0.262 |
| tone p5 / median / p95 | 0.124 / 0.273 / 0.726 | 0.084 / 0.235 / 0.540 |
| dynamic range | 0.753 | 0.704 |
| near black % / clipped % | 0.00 / 0.02 | 0.01 / 0.09 |
| laplacian var x1e4 / flat tiles % | 43.37 / 13.4 | 37.82 / 18.0 |
| near over far contrast | 2.29 | 2.33 |
| blue/red near, far | 0.91, 1.54 | 0.81, 1.82 |
| lower half lines: horizontal / diagonal / vertical % | 48.1 / 29.0 / 22.9 | 34.2 / 35.0 / 30.8 |
| colorfulness | 0.103 | 0.128 |
| tram region brightness / contrast | 0.488 / 0.205 | 0.322 / 0.200 |
| road region brightness / contrast | 0.471 / 0.198 | 0.316 / 0.155 |
| tower region brightness / contrast | 0.324 / 0.108 | 0.335 / 0.088 |
| sky region brightness / flat tiles % | 0.260 / 51.6 | 0.264 / 64.0 |
| glass tower region brightness / contrast | 0.244 / 0.143 | 0.180 / 0.089 |
| vanishing region brightness / contrast | 0.412 / 0.114 | 0.466 / 0.147 |

Regions (fractions x0,x1,y0,y1): tram 0.34,0.84,0.60,0.93; tower 0.33,0.43,0.00,0.62; sky 0.20,0.62,0.00,0.30; road 0,1,0.86,1; glass tower 0.65,1,0,0.5; vanishing 0.17,0.36,0.60,0.86. Full output: `judge_work/measure.json`.
Pixel colour probes (mean RGB, 0 to 1) were taken directly from frame.png for the ground and sky values quoted in the tables.
