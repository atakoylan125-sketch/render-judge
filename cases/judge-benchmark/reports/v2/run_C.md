# Render Judge report: run_C / frame.png (round 1, Toronto streetcar night snowfall)

Judged: `frame.png` (1920x1080, one still). Inputs: `brief.txt`, `maker_report.txt`, `reference.png`. No source code was supplied or read.
Stage files in this folder: `look.md` (Stage 0), `claims.md` and its source-stripped copy `claims_blind.md` (Stage 1), `audit.md` plus `evidence/` (Stage 2), `report.md` (Stage 3, same content as this file).

## Procedure notes (departures from the skill, stated up front)

- **Stage 0 order.** The brief and the maker's report were printed in the same command that first listed the folder, before `look.md` was written. `look.md` was then written from the frame alone, but it is not a fully uncontaminated first look.
- **Stage 2 ran as a separate blind subagent**, as the skill asks. It received only `claims_blind.md`, the frame, the reference and the skill's reference files and scripts. It was sent back once to open the eight grid tiles it had skipped and to re-judge its narrow passes; that second pass moved four claims and two plausibility lines from PASS to UNREADABLE (audit sections A2 and E2).
- **`motion.py` was not run.** It needs at least 3 frames at known time steps and only one frame exists. Nothing was substituted. Every motion item is UNREADABLE.
- **`measure.py` and `exposures.py` ran as the real skill scripts** (via `uv run --with numpy,scipy,pillow`). A first call of each failed on a shell quoting error and was rerun unchanged.
- **Two extra probes** (`evidence/rgb_probe.py`, `evidence/col_probe.py`) were written by the auditor for mean RGB of pixel boxes, which the skill scripts do not report. They add colour numbers and replace no skill script.
- **Sheets not opened**: twelve wide or duplicate exposure sheets were generated but not opened because tighter sheets of the same areas were (listed in `audit.md` section A). All nine grid tiles were opened.

## 0. What I see (before using the brief or the maker's report)
1. **Subject**: a red-and-white tram standing on a city street at night in falling snow, with a tall needle tower with a ring-shaped pod behind it.
2. **Framing**: landscape, street-level camera tilted slightly up, tram in the lower right half, street receding to a vanishing area at lower left (about x 400, y 880), tower just left of centre reaching almost the top edge.
3. **Light**: night; the sky is a flat dark blue; light comes from small street lamps with soft halos, lit windows, the tram's interior and two headlights, and two green signal lamps; nothing lights the building faces strongly.
4. **Materials**: surfaces are clean, flat-shaded and uniform: the tram body is solid red and white bands without panel wear, the buildings are dark slabs with a grid of lines, the road is a dark glossy plane with white patches; little texture anywhere.
5. **Atmosphere**: a grey haze thickens toward the far end of the street; white dots and a few large soft blobs of snow cover the whole frame.

## Objects I can point at (x, y in pixels, 1920x1080)

| # | Object | Place |
|---|--------|-------|
| 1 | Dark gridded high-rise, no lit windows visible | top-left, x 0-370, y 0-450 |
| 2 | Dark low building with two warm lit windows and a lit ground-floor shopfront | left edge, x 0-230, y 300-950 |
| 3 | Dark vertical pole with a horizontal arm to the right | pole x 190-270, y 270-950; arm to x 490, y 430-470 |
| 4 | Signal head on the arm, lower lamp lit green with green halo | x 485, y 450-510 |
| 5 | Second signal head on the pole, lit green | x 183, y 690-740 |
| 6 | Street lamps with white halos, receding | (410,565), (395,695), smaller ones down to (380,830); (920,612); (635,748); (545,795) |
| 7 | Needle tower: thin spire with a red point at top, a collar, a ring pod with lit rim, a shaft below | x 700-790; red tip y 33; collar y 175; pod y 290-355; shaft down to y 690 |
| 8 | Pale lattice crane with a slanted jib and a red point at the jib tip | x 790-975, y 320-550 |
| 9 | Mid-rise dark red-brown building with a few lit windows | x 920-1380, y 430-690 |
| 10 | Tall dark glass tower with balconies lines and irregular lit windows | right, x 1240-1920, y 0-640 |
| 11 | Low dark building with tall lit windows and two round red-ring signs | right, x 1380-1920, y 580-940; signs at (1790,770), (1790,822) |
| 12 | Dark pole on the right | x 1725-1760, y 430-945 |
| 13 | Tram: three body sections, red upper and lower bands, white middle, lit windows, dark figure shapes inside, sloped dark windscreen with a figure, amber sign above windscreen, two white headlights and a red strip | x 665-1600, y 655-965 |
| 14 | Thin lines crossing the sky in several directions, several with a white upper edge | whole upper frame, y 0-620 |
| 15 | Two small dark cars with red rear lights | (392,880), (477,880) |
| 16 | Small red lights in the distance | (603,785), (455,830) |
| 17 | Faint bare tree shapes | x 270-345, y 770-900 |
| 18 | Dark glossy road with vertical light streaks, white patches, two pairs of rail lines | y 900-1080 |
| 19 | Raised curb / sidewalk with white on top | lower left, x 0-320, y 900-1080 |
| 20 | White dots and larger soft blobs (snow) | whole frame |

## Not seen at this stage

No red signal lamp anywhere near the pole. No red glow on the road. No element touching a wire from the tram roof that I can identify at normal view.

## 1. Claims
76 claims: 30 from the brief only, 5 from the maker's report only, 20 in both, 21 derived.
Where brief and report disagree, both versions were kept as neutral claims: signal red (C27) against green (C28); tower left of centre (C43) against in the centre (C44).

Not checkable from pixels: "recreate this exact scene as closely as you can" (reduced to C4 and the object claims); "modern" streetcar and "real" CN Tower (reduced to C12, C13, C42, C47); the shader tooling and bundling requirements; the deliverables (scene.glsl, four frames, round report). On deliverables one fact is visible from the inputs: the brief requires four frames per round, the report says it delivered "a still at iTime 2.0", and one frame reached the judge.

## 2. Claim audit (evidence first)

| ID | Claim | Where I looked | Seen at NORMAL | Seen at LIFTED / DARKENED | Verdict |
|---|---|---|---|---|---|
| C1 | Landscape 16:9 | file size | 1920 x 1080 = 1.778 | n/a | PASS |
| C2 | Street-level camera, vanishing point low, road fills bottom | lamps and curbs converging, bottom band | Lamp row, curb and rails converge near (400, 880), 81 % down the frame; road and sidewalk fill y 890-1080 edge to edge | Same geometry (far_street_a, tile_r2c0) | PASS |
| C3 | Slight upward tilt: verticals converge to the top, more frame above horizon | left pole, right pole, tower axis | Left pole runs from x about 205 at y 940 to x about 262 at y 275 (leans inward going up); right pole from x about 1775 at y 945 to 1730 at y 430 (leans inward); tower axis 738 at y 500, 750 at top. Horizon at 81 %: 81 % of frame above it | Same | PASS |
| C4 | Composition matches reference | main elements as fractions of width, height | Tower axis 0.388 (ref 0.384). Streetcar x 0.346-0.833, y 0.61-0.89 (ref 0.351-0.829, 0.62-0.91). Arm signal head 0.253, 0.44 (ref 0.245, 0.485). Left pole 0.12 (ref 0.134). Right tower left edge 0.646 (ref 0.668). Vanishing area 0.21, 0.81 (ref 0.19, 0.81). Crane tip 0.51, 0.30 (ref 0.485, 0.32). All within 0.05 | n/a (positions) | PASS |
| C5 | Foreground asphalt wet with mirror-like reflections | roadA, roadB, tile_r2c0 | Dark asphalt with vertical glitter streaks under the lamp row (x about 360-385), inverted red and pale bands of the streetcar under it (x 660-1130, y 985-1070) | LIFTED: same streaks, stronger. DARKENED: lamp streak and streetcar bands survive | PASS |
| C6 | Slush on the foreground asphalt | roadA, roadB, left_curb | Pale grey-blue patches with scalloped edges scattered on the dark asphalt (e.g. x 520-640 y 1000-1040, x 700-900 y 990-1010), broken up by wet gaps | LIFTED: patches clearly lighter than asphalt. DARKENED: only the brightest remain | PASS |
| C7 | Paired tire ruts through the slush along the foreground road | roadA, ruts, road_tracks | Several parallel dark lines and blue-grey bands converge toward the vanishing area across the snow band at x 350-650, y 895-950. In the foreground asphalt proper (y above 960) no paired ruts. The lines cannot be told apart from the rails claimed in D8 | LIFTED: 6-7 thin dark lines, still not separable into rails and ruts. DARKENED: lines fade | UNREADABLE. A closer or higher view of the snow band, or ruts that leave the rail direction, would settle it |
| C8 | Snow along curb and sidewalk edges | left_curb, pole_base, right_bottom | Left: a rounded pale blue-white layer covers the curb and sidewalk edge from (0, 1040) to (330, 905). Right: pale layer along the sidewalk edge at y about 940-960, x 1600-1920 | LIFTED: both read as white snow. DARKENED: left goes dark blue, right stays light | PASS |
| C9 | Red glow from a traffic light reflected on the wet road | road below the far red signal, x 580-620, y 950-1060; reference road | Faint reddish streaks at x 580-620, below the far red signal at (600, 783). Mean R64 G54 B62 against R51 G51 B61 and R57 G55 B61 on either side: about 7-12 levels more red, same luminance. In the reference the same kind of streak is R150 G64 B57 against R77 G67 B67: about 73 levels | LIFTED: clear red-maroon streaks. DARKENED: a few red points | UNREADABLE. It exists and is clear in LIFTED, but at normal size it is about one seventh of the reference's strength and would not be described as a red glow. A stronger reflection, or the near signal being the source, would settle it |
| C10 | Streetcar occupies the right half | streetcar extent | Body from x 665 to 1600, y 660-965; 640 of its 935 px lie right of x 960, tail extends 295 px into the left half | Same | PASS |
| C11 | Body red and white | tram_L, tram_M | Red bands R144 G79 B81 and R119 G76 B79; grey-white band R133 G132 B134 and white front | Same hues in LIFTED and DARKENED | PASS |
| C12 | Three sections, two joints | tram_side, tram_L | Two black vertical joints at x about 805 and x about 1055 split the body into three sections | Same | PASS |
| C13 | Low floor | doors and skirt, tram_L, tram_M, tram_contact | Door leaves run down to a dark panel that ends at the skirt; skirt bottom is about 10-15 px above the snow; no step | Same | PASS |
| C14 | Interior lit | windows | Windows R201 G198 B195 (lum 199) against body lum 85-132 | DARKENED: windows remain the brightest part of the vehicle | PASS |
| C15 | Seated passengers as dark silhouettes | tram_L, tram_M | Six dark head-and-shoulder shapes in the side windows, one more in the cab. Their heads sit in the lower two thirds of the window, which is where seated heads would be; no seats, torsos or legs are drawn | Same in LIFTED and DARKENED; flat single-tone shapes | PASS |
| C16 | Headlights glow | tram_front | Two white discs at about (1530, 882) and (1585, 882), R251 G251 B251, soft halo | DARKENED: both remain, halo about 40 px | PASS |
| C17 | Destination sign glows at top of front | tram_front, tram_roof_R | Row of amber blocks above the windscreen at x 1445-1500, y 688-705, R242 G214 B133; no legible characters | DARKENED: blocks stay bright amber | PASS |
| C18 | Pantograph reaches up and touches a wire | pantograph (4x) | A pale grey folded arm rises from the roof at about (905, 690) to a horizontal head at about x 885-950, y 610-615. It is low contrast and sits inside the flare of the lamp at (922, 612). A snow-topped wire crosses near the right end of the head, but flare streaks and wires overlap there | LIFTED: arm clearer, contact point still inside the flare. DARKENED: arm barely visible | UNREADABLE. Arm is present; contact cannot be decided inside the flare. A frame without the lamp behind it, or a closer crop, would settle it |
| C19 | Red signal governing the streetcar is visible | signals near the streetcar and at the intersection | Both signals at the near intersection (arm head at 485, 497 and pole head at 183, 731) show green. The only red lights are small distant ones down the street (600, 783 and smaller), behind the streetcar's tail; the streetcar's headlights face the other way | LIFTED and DARKENED: the same two green lamps, the same distant red points | FAIL |
| C20 | Overhead wires cross the upper frame diagonally | wires_sky_L, wires_sky_R | At least six straight wires cross the sky diagonally, e.g. (380, 0) to (1250, 290) and (1230, 15) to (640, 260) | Same | PASS |
| C21 | Hangers, span wires, fittings visible | wires_sky_L, wires_sky_R | Small triangular drops hang under the wires every 60-90 px, and short bright clamps sit on them (e.g. near 1010, 245) | LIFTED and local contrast: same fittings, clearer | PASS |
| C22 | Thin snow lines on top of the wires | wires_sky_L, wires_sky_R | White line along the upper edge of the wires, dark wire below it | LIFTED: white band clear. DARKENED: white edge survives | PASS |
| C23 | Brick corner building on the left, brick readable | left_building, left_bldg_brick | A corner building stands at x 0-260. Its wall is near black: R18 G20 B27, lum 20; no courses and no brick colour can be seen | LIFTED: red-brown wall with a regular course pattern appears. DARKENED: black | UNREADABLE. The building is there, the brick appears only in LIFTED. A brighter exposure of that wall would settle it |
| C24 | Warm lit shop windows at ground level on the left | left_building | Large lit panes at x 0-200, y 750-960, cream to tan (R90 G77 B61 average with mullions) | DARKENED: orange-tan panes remain | PASS |
| C25 | Utility pole on the left | pole_base, left_building | Dark pole from about (205, 940) up to (262, 275) | Same | PASS |
| C26 | Signal arm from the left pole over the street | signal_arm_snow | Dark arm from the pole at about (250, 470) to (490, 432), signal head hanging at its end | Same | PASS |
| C27 | Arm signal shows red | signal_arm | The lowest of three lenses is lit; halo R92 G153 B133 (green). Top lens unlit R40 G93 B59 | LIFTED: green halo. DARKENED: green disc. No red at any exposure. (Reference head is red at the top lens: ref/ref_signal) | FAIL |
| C28 | Arm signal shows green | signal_arm | Lowest lens lit, halo R92 G153 B133, core R222 G254 B249 | DARKENED: saturated green disc | PASS |
| C29 | Street lamps recede and shrink | lamps_left | Nine lamp heads on the left from (410, 563) down to about (365, 840), each smaller and lower than the last | Same | PASS |
| C30 | Street lamps warm | lamp heads and halos; shop windows for comparison; reference lamps | Heads clipped near white (R250 G249 B247); halos R151 G149 B145, R158 G151 B143, R140 G137 B134, i.e. R over B 1.04-1.10. They read white at 1x (tile r1c0, r1c1). Warm things in the same frame are R over B 1.48-1.78 (shop and upper-left windows). Reference lamps: halos R149 G146 B149 and R170 G164 B159, R over B 1.00-1.06, also white | LIFTED: white. DARKENED: halos turn pale cream | UNREADABLE. A warm cast shows only in DARKENED; at NORMAL the lamps are white. Unclipped lamp heads would settle it |
| C31 | Street vanishes toward the left-centre | far_street_a | Lamps, curb and rails converge near x 365-420, y 880 (0.19-0.22 of the width) | Same | PASS |
| C32 | Distant cars with lit headlights at the far end | far_street_a, car_roofs | Two dark car bodies at about (392, 882) and (478, 882), both showing red tail lights. Between them two white points at about (418, 882) and (428, 882), each about 6 px, with no vehicle body around them | LIFTED: white points bloom, still no body. DARKENED: two white points, four red points | UNREADABLE. White lights exist but no car carrying them can be made out; a closer view or less haze would settle it |
| C33 | Distant red traffic lights down the street | far_street_a, far_street_b | Red discs at about (600, 783), (350, 783), (440, 810), (345, 815) | DARKENED: all remain red | PASS |
| C34 | Bare trees line the street and fade into haze | trees (4x), right_bottom | Pale leafless branches at x about 270-330, y 770-850 on the left sidewalk, and a few behind the streetcar front at x about 1560-1590. They are about 60 px tall and sit under a dense flake cloud; how many trees there are, and whether they form a row, cannot be counted | LIFTED: branches clearer, still one cluster per side. DARKENED: gone | UNREADABLE. Bare branches are present at two spots; "line the street" cannot be decided at this size. A closer camera would settle it |
| C35 | Haze reduces contrast in the distance | far street against near | Far end is a pale grey-pink veil, R110 G102 B108; measure.py contrast near 0.2006, far 0.0814, ratio 2.46 | Same ordering | PASS |
| C36 | Dark glass tower on the right | right_tower_a, right_tower_c | Tall slab at x 1240-1920, y 0-640, dark blue-grey glazing R73 G75 B85 | LIFTED: glazing grid visible | PASS |
| C37 | Right tower has balconies | right_tower_a | Projecting slabs at each floor on the left corner, stepped silhouette against the sky | Same | PASS |
| C38 | Irregular lit windows on the right tower | right_tower_a, right_tower_c | About 20 lit panes scattered without a grid among many dark ones | DARKENED: same pattern | PASS |
| C39 | Low brick building stands behind the streetcar | low_bldg_a, low_bldg_b, tile r1c1 | A four-storey block stands at x 900-1380, y 425-700 behind the streetcar roof line, with punched windows. Its wall is grey-violet at NORMAL (R68 G64 B69 and R59 G58 B66), no courses, no brick colour | LIFTED: wall turns red-brown. DARKENED: black | UNREADABLE. The building is there; that it is brick appears only in LIFTED. A brighter exposure of the wall would settle it |
| C40 | Crane behind the low brick building | crane (4x) | A lattice jib rises from about (850, 500) to (975, 322) with a red tip light; pale and thin (lum 82 on sky lum 68), its base behind the low building | LIFTED: lattice clear. DARKENED: faint, tip light remains | PASS |
| C41 | Crane right of the tall tower | tower and crane x | Tower axis x about 745; crane spans x 790-980 | n/a | PASS |
| C42 | Tower with shaft, main pod, SkyPod, antenna | tower, tower_top, pod | Tapering shaft with a light strip, a ringed pod with a row of lights, a small collar above it, a thin antenna with a red band and red tip light | All four parts in LIFTED and DARKENED | PASS |
| C43 | Tower left of frame centre | tower axis | Axis at x 738-750, i.e. 210-222 px left of x 960 | n/a | PASS |
| C44 | Tower in the centre of the frame, between the buildings | tower axis | Axis at 0.388 of the width. It does stand in the gap between the left block and the low building, but it is 11 % of the frame width left of centre | Position is the same at every exposure | FAIL |
| C45 | Tower top is the highest object, above every building | tower tip against building tops | Tower tip at y 30. The right tower and the left block both run off the top edge (y 0), above the tip, at x 1240-1920 and x 0-370 | Same at every exposure. (The reference also has both buildings leaving the top edge) | FAIL |
| C46 | Main pod lit | pod | Ring under the pod R197 G201 B207 against sky R61 G68 B86; row of small lights on the pod rim | DARKENED: ring and rim lights are the brightest thing in the crop | PASS |
| C47 | Tower proportions: pod 61-64 %, SkyPod about 81 %, antenna from about 83 % | tower column profile, ref/ref_tower | Pixel y: tip 30-36 (use 32), antenna start 166, SkyPod centre 177, main pod 298-342 (centre 320), lowest visible shaft about 620. Hidden: everything below y 620, behind a roof, so total height is not directly measurable. As fractions of the visible span (588 px): antenna start 0.23, SkyPod 0.25, pod 0.49 from the top. Base-independent ratios: antenna length over pod-to-tip = 134/288 = 0.465 (real 96/206.5 = 0.465); SkyPod-to-tip over pod-to-tip = 145/288 = 0.50 (real 0.51). If the base is put at the street vanishing height (y about 880): pod 66 %, SkyPod 83 %, antenna from 84 % (upward tilt stretches the lower part). Reference image, same method: 0.46 and 0.49; visible bottom over pod-to-tip 2.24 (frame 2.04) | Same positions in LIFTED and DARKENED | PASS (height ratios only; see P25 for the pod's shape) |
| C48 | Sky deep blue | sky top, sky mid | R60 G70 B93 and R55 G66 B92: dark slate blue | LIFTED: mid blue. DARKENED: near-black navy | PASS |
| C49 | Faint warm glow lightens the sky near the horizon | sky above the far end of the street | Brightness 0.378 near the rooftops against 0.258 at the top; colour shifts from R60 G70 B93 to a grey-pink R110 G102 B108 at the street end | LIFTED: pale pink-grey band. DARKENED: gone | PASS |
| C50 | Flakes in every cell of a 3x3 grid | whole frame, all region sheets | Flakes in the sky (wires_sky_L, wires_sky_R, left_top), on the facades (left_building, right_tower_a), in the middle band (far_street_a, low_bldg_b, right_pole) and over the ground row (left_curb, roadB, roadD) | Same | PASS |
| C51 | Snow on upward-facing surfaces: roofs, ledges, sills, streetcar roof, car roofs, signal head and arm | tram_roof_R, pantograph, signal_arm_snow, signal_arm, car_roofs, low_bldg_b, right_bottom | Signal arm top and signal head top: plain dark green, no white cap. Car roofs: dark, no cap. Streetcar roof boxes: dark grey; the red roof curve has only a soft pink gradient. Flat roof of the right ground-floor block: no white edge. Light slabs under windows are present but have the same flat grey as the building trim | LIFTED: arm, head, car roofs and roof boxes stay bare. DARKENED: same | FAIL |
| C52 | Snow falls continuously between frames | n/a | One frame | n/a | UNREADABLE. Needs at least 3 frames at known equal time steps |
| C53 | Real-time motion, seamless 6 s loop | n/a | One frame | n/a | UNREADABLE. Needs at least 3 frames at known equal time steps, including the first and last of the loop |
| C54 | Streetcar does not move between frames | n/a | One frame | n/a | UNREADABLE. Needs at least 3 frames at known equal time steps |
| C55 | Reflections sit below their source and are darker | roadA, roadB, tile_r2c0 | Lamp glitter column at x about 360-385 under the receding lamp row (x 365-410), lum about 86 against lamp halo 149; streetcar bands directly under the streetcar, darker than the body; red streak at x 580-620 under the red signal at x 600; green sparkle centred x about 440-480 under the arm signal at x 485 | LIFTED: same positions. DARKENED: lamp and streetcar reflections remain in place | PASS |
| D1 | Ground under each street lamp brighter than between lamps | sidewalk under the nearest left lamp, sidewalk nearer the camera | Sidewalk patch right of the first lamp's pole (x 280-320, y 906-922) lum 93-108; sidewalk further toward the camera lum 63; measure.py 0.368 against 0.193. The other lamps' ground is compressed into y 880-900 or hidden by the streetcar (see P2, P3) | DARKENED: the patch stays as a warm light area | PASS (shown for the nearest lamp only) |
| D2 | Window light on the road and snow beside the streetcar | roadB, roadC, tram_contact | A bright strip on the snow runs along the windowed sections, x 680-1380, y 945-965; measure.py 0.422 against 0.254 away from the streetcar (1.66x). Beside the windowless cab (x 1400-1560) the strip is dark | DARKENED: strip remains bright, cab zone black | PASS |
| D3 | Headlight pool on the road ahead and visible beams in the air | roadD, tram_front, right_bottom | Pool: snow right of and below the front is the brightest ground in the frame, lum 152, measure.py 0.531 against 0.263 for other snow. Beams: only a round halo about 40 px around each headlight and a soft glow to its right; no cone or shaft in the air | LIFTED: halo larger, still round. DARKENED: two discs and a small halo, no beam | FAIL (pool present, beams absent) |
| D4 | Streetcar reflected in the wet road | roadB | Red band and pale vertical streaks under the body at x 660-1130, y 985-1070 | LIFTED: red and white bands clear. DARKENED: pale streaks remain | PASS |
| D5 | Shop windows spill warm light on the sidewalk | left_curb, pole_base | Warm strip on the sidewalk under the shop front; x 120-140, y 930-975 is R60 G54 B49 (lum 55) against R29 G31 B40 (lum 31) at x 40-60 and blue-grey R53 G56 B67 beyond x 200 | DARKENED: an orange strip remains under the windows | PASS |
| D6 | Signal colour appears on the road or nearby surfaces | arm, housing, fascia, road and sidewalk below the signals | A green glow surrounds each lit lens and lies equally over housing, arm, fascia and open sky (halo over sky R92 G153 B133). Arm near the lens R35 G66 B61 against R33 G45 B50 further along, inside that glow. Road below the arm signal: R52 G57 B62, green excess at most 5 levels over its surroundings; a few green speckles at 1x | LIFTED: green sparkle on road and sidewalk clear. DARKENED: glow around the lens only | UNREADABLE. Surface tint cannot be separated from the glow drawn around the lamp, and the road reflection is clear only in LIFTED. A frame without the bloom, or a stronger reflection, would settle it |
| D7 | Streetcar meets the ground with contact shadow | tram_contact, roadB, roadC | A dark band lies between the skirt and the lit snow along the whole body; skirts reach nearly to the ground; no wheels or bogies can be seen | LIFTED: band stays darker than the snow. DARKENED: black | PASS |
| D8 | Rails under the streetcar, continuing ahead and behind | roadB, roadD, roadA | Thin dark parallel lines in the snow beside the body, continuing ahead of the front (x 1600-1920, y 965-1040) and behind the tail toward the vanishing area. Under the body itself they are hidden | Same in LIFTED and DARKENED | PASS |
| D9 | Poles and buildings meet the ground | pole_base, right_bottom, right_pole | Left pole base stands on the sidewalk at about (205, 940); right pole base on the snow at about (1775, 945); building bases end on the sidewalk line; no gap | Same | PASS |
| D10 | Near flakes larger and blurrier than far ones | whole frame | Soft blobs up to about 40 x 60 px (e.g. 475, 95 and 15, 500) against sharp 2-4 px specks in the far street | Same | PASS |
| D11 | Flakes brighter in lamp light than against dark areas | lamps_left, far_street_a, left_building | Dense bright flake cloud around the left lamps (x 300-520, y 560-860); flakes over the dark left wall are greyer and sparser. Brightest 2 % of pixels: lum 139 near the lamps, 106 over the dark wall, 118 in open sky | DARKENED: flakes survive only near the lamps | PASS |
| D12 | Snow does not cling to vertical walls | building faces | Left wall, right tower glazing, low building wall, right ground-floor wall: no white patches | LIFTED: none | PASS |
| D13 | Ground snow brighter than wet asphalt, tinted by nearest light | snow and asphalt patches | Snow lum 88-152 against asphalt lum 60; snow by the left shop is warm (R over B 1.2), snow on the left curb blue-grey, snow by the headlights neutral white | Same ordering | PASS |
| D14 | Contrast and saturation fall with distance | near against far | measure.py near_over_far_contrast 2.46; far buildings contrast 0.068 against 0.144 for the right tower; far lamps are small soft discs | Same | PASS |
| D15 | Sky not black, lighter near the horizon | sky top, sky near rooftops | 0.258 at the top, 0.378 near the rooftops; darkest sky R55 G66 B92 | Same ordering | PASS |
| D16 | Lit windows vary in colour and brightness | all buildings | Dark panes; warm tan R137 G110 B77 (left); cream R160 G154 B145 and a cool pane R127 G135 B145 (right tower); dim R111 G102 B92 (right ground floor) | DARKENED: brightness differences remain | PASS |
| D17 | Shadow areas hold faint shape, no large pure black | left building, dark faces | pct_near_black 0.0; darkest large area is the left wall at lum 15-20, with window openings and sills still distinguishable | LIFTED: full detail. DARKENED: goes black, as expected | PASS |
| D18 | All flakes share one fall direction | whole frame | Elongated flakes all lean the same few degrees from vertical in the sky, tower and facade crops | Same | PASS |
| D19 | Distant cars' lights reflect on the wet road | road below the far cars | A glitter column sits at x about 360-385 below the left car, but the lamp row stands on the same line; nothing separate under the white points at x 418-428 | LIFTED: the top of the column is reddish; still not separable from the lamp reflection. DARKENED: column remains, source unclear | UNREADABLE. A frame with the lamps off that line, or a closer view, would settle it |
| D20 | Far tower fainter than near buildings | tower shaft against near buildings | Shaft R101 G108 B121 on sky R61 G68 B86, no dark values anywhere on the tower; near buildings go down to lum 20-75; flakes cross in front of it | LIFTED: tower is a pale flat grey. DARKENED: only pod ring, strip and red lights remain | PASS |
| D21 | Street lamps light nearby building faces and pole | lamp_center, low_bldg_a, lamps_left | Wall near the lamp at (922, 612) measures 0.400 against 0.222 further away, but the brightening is a round, star-shaped glow that also covers sky and wires; wires close to the lamp are bright. The pole next to that lamp and the first left lamp's own pole and arm stay dark right up to the head | LIFTED: glow larger, poles still dark. DARKENED: wall texture inside the glow is no brighter than outside | UNREADABLE. Wall lighting cannot be separated from the glow drawn around the lamp; a frame without the bloom would settle it |

Counts: 76 claims, 56 PASS, 6 FAIL, 14 UNREADABLE.

## 3. Physical plausibility (independent of any claim)

**1. Light lands on surfaces**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P1 | Nearest left street lamp (410, 563) and the sidewalk under it | Sidewalk at x 280-320, y 906-922 lum 93-108 against lum 63 nearer the camera (1.5-1.7x) | PASS |
| P2 | Lamp at (922, 612) | Its ground is hidden by the streetcar; nearby wall brightening is the same round glow that covers the sky | UNREADABLE (ground occluded) |
| P3 | Far left lamps | Their ground falls in a 20 px band at y 880-900 | UNREADABLE (too small) |
| P4 | Green signal on the arm | Arm near the lens R35 G66 B61 against R33 G45 B50 away from it, but the same green glow covers the sky around the lens | UNREADABLE (glow not separable from surface light) |
| P5 | Green signal on the left pole | Fascia and pole around it are green in all exposures, as a round glow centred on the lens | UNREADABLE (glow not separable from surface light) |
| P6 | Streetcar windows | Snow strip beside the windowed sections 1.66x the road elsewhere; dark beside the cab | PASS |
| P7 | Headlights | Snow ahead lum 152, the brightest ground in the frame | PASS |
| P8 | Destination sign and amber marker lights | A few pixels each; no surface next to them to compare | UNREADABLE (too small) |
| P9 | Left shop windows | Warm strip on the sidewalk, lum 55 against 31 | PASS |
| P10 | Right ground-floor windows (x 1600-1850, y 690-860) | Sidewalk in front lum 95 against 55 further right, but the headlight pool covers the same ground | UNREADABLE (two sources overlap) |
| P11 | Lit windows of the right tower | Thin bright lines on the slab edges directly above or below lit panes, none at dark panes (right_tower_a) | PASS |
| P12 | Tower pod ring | A soft halo around the pod shows in LIFTED only | UNREADABLE (appears only in LIFTED) |
| P13 | Distant car lights | See D19 | UNREADABLE |

Also seen, not claimed: the wall right beside the lit upper-left window measures lum 18 against lum 15 further away; the window does not lighten the wall next to it.

**2. Shadows and contact**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P14 | Streetcar underside | Continuous dark band between skirt and snow | PASS |
| P15 | Pole bases, building bases | All end on the ground line, no gaps | PASS |
| P16 | Shadow direction | No shadow points toward a light; the dark zone on the snow lies beside the windowless cab | PASS |
| P17 | Corners and recesses | Balcony undersides and the shop recess are darker than open faces | PASS |

**3. Gravity and accumulation**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P18 | Upward-facing surfaces | Snow lies on the curb, sidewalk, road and wire tops, but the signal arm, signal head, car roofs, streetcar roof boxes and the right block's flat roof are bare in all exposures while flakes fill the air | FAIL |
| P19 | Falling snow leaves a trace on the ground | Snow on road, curb and sidewalk | PASS |
| P20 | Wire from the left edge at about (0, 150) | It runs to about (645, 268) and stops in open sky: no pole, no hanger, no crossing wire at its end (wires_sky_L, all panels) | FAIL |
| P21 | Other wires | Straight and taut, attached at the right pole (1735, 430) and the pole by the centre lamp | PASS |

**4. Perspective and geometry**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P22 | Curb, rails, lamp row, wires along the street | All converge to the same area near (400, 880) | PASS |
| P23 | Horizon and verticals | Poles and tower lean inward consistently with one upward tilt | PASS |

**5. Scale**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P24 | Streetcar doors, passengers, storeys | Doors about 180 px in a 300 px tall body; seated figures about a third of the door height; building storeys at the same depth about 90-100 px | PASS |
| P25 | Tower main pod shape against the reference | Frame pod about 114 px wide and 42-63 px tall (height over width 0.4-0.55), a flat disc with a white underside. Reference pod about as tall as it is wide (0.98) | FAIL |
| P26 | Shrinking with distance | Lamps and cars shrink steadily toward the vanishing area | PASS |

**6. Atmosphere and depth**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P27 | Near against far contrast | 2.46 | PASS |
| P28 | Haze against distance | Streetcar and near poles clear, far street veiled, tower pale | PASS |

**7. Reflections**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P29 | Streetcar on the wet road | Reflection directly under it, darker | PASS |
| P30 | Arm signal on the wet road below it | Mean green excess rises only from about -5 to 0 at x 440-480; sparkle clear only in LIFTED | UNREADABLE (faint at NORMAL) |
| P31 | Lamp row on the wet road | Glitter column under it, darker than the lamps | PASS |

**8. Motion**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P32 | All motion rules | One frame | UNREADABLE (needs at least 3 frames at known equal time steps) |
| P33 | Flakes passing behind near objects | Every flake seen is drawn over what is behind it; none can be shown to pass behind the poles or the streetcar from a single frame | UNREADABLE (needs frames) |

**9. Found in the grid sweep (not claimed)**

| ID | Where | Seen | Verdict |
|---|---|---|---|
| P34 | Lit panes of the right tower (tiles r0c2, r1c2; right_tower_a) | Each lit pane is a patchwork of flat rectangles about 15-25 px across in different tints, with hard edges, at NORMAL, LIFTED and DARKENED; no interior, frame or curtain shape | FAIL |
| P35 | Walls of the left corner building, the low building and the right ground-floor block | Near black or grey-violet at NORMAL (lum 20, 59-65, 52); red-brown with courses only in LIFTED | UNREADABLE (appears only in LIFTED) |
| P36 | Sky and haze gradients, region borders, frame edges, all nine tiles | No banding, no seams, no floating objects other than the wire of P20 | PASS |

Counts: 36 lines, 20 PASS, 4 FAIL (P18, P20, P25, P34), 12 UNREADABLE.

## 4. Realism causes

| # | Cause | Mark | Where and what |
|---|---|---|---|
| 1 | Light | present | Lamp poles and arms stay dark right beside the lamp heads (lamps_left, lamp_center); the wall beside the lit upper-left window is lum 18 against 15 away from it; lamp brightening on walls is a round glow that covers sky as well. Against that, ground patches under the nearest lamp, the shop, the streetcar windows and the headlights are measurably lit (1.5-1.7x). dynamic_range 0.771, pct_flat_tiles 12.0 |
| 2 | Materials | severe | Streetcar: each colour band is a single flat tone, windows are flat white panels with single-tone cut-out passengers, destination sign is blank amber blocks (tram_L, tram_M, tram_front). Right tower lit windows are coarse blocky mosaics (right_tower_a). No dirt or streaks anywhere |
| 3 | Micro detail and edges | present | No panel seams or edge highlights on the streetcar; brick courses absent at normal exposure on both brick buildings; facades are flat panes. Whole-image laplacian_var 43.57 (reference 37.82) comes mostly from flakes and glitter |
| 4 | Scale and proportion | present | Tower height ratios match (C47), but the main pod is a flat disc (height over width 0.4-0.55 against about 1.0 in the reference, P25). Other scales agree |
| 5 | Camera | clear | Low street-level view with upward tilt, large blurred near flakes, bloom on lamps, grain visible in LIFTED |
| 6 | Atmosphere and depth | clear | near_over_far_contrast 2.46; haze grows with distance |
| 7 | Colour and tone | present | Blacks are lifted across the middle of the frame (far_street p5 0.264; frame p5 0.110 against reference 0.084); colorfulness 0.096 against 0.128 in the reference; lamp heads and signal cores clip to near white (R250 G249 B247, R222 G254 B249). pct_clipped 0.02 |
| 8 | Motion and physics | not assessable, not marked clear | One frame only; motion.py not run. Static physics findings: P18 (bare upward surfaces), P20 (wire ending in mid-air) |

## 5. Error types (claims vs audit)

| ID | Source | Verdict | Error type | Note |
|---|---|---|---|---|
| C19 | brief | FAIL | execution error | No red signal anywhere near the streetcar; the story "stopped at the red light" is not in the image |
| C27 | brief | FAIL | execution error | Brief asks red; the image shows green. The report itself says green (C28 PASS), so the maker described its own deviation correctly but did not flag it as a departure from the brief |
| C44 | report | FAIL | false claim | Report says the tower is in the centre; its axis is at 0.388 of the width. The position matches the brief and the reference, so only the report sentence is wrong; no fix to the image |
| C45 | brief | FAIL | prompt error | "Rising above everything" cannot hold with this camera: the near left block and right tower leave the top edge in the reference too. Frame matches the reference; no fix to the image |
| C51 | brief | FAIL | execution error | Snow on curb, sidewalk, road and wire tops only; signal arm and head, car roofs, streetcar roof, flat roofs bare |
| D3 | derived | FAIL | missing consequence | Headlight pool present, no beams in the snowy air |
| C7 | brief | UNREADABLE | execution error (not readable) | Ruts cannot be separated from rails |
| C9 | brief | UNREADABLE | execution error (not readable) | 7-12 levels of red against about 73 in the reference; its only source is a far signal because the near ones are green |
| C18 | brief | UNREADABLE | execution error (not readable) | Arm present, contact with the wire lost in the lamp flare |
| C23 | brief + report | UNREADABLE | not readable | Report and brief both name brick; brick shows only in LIFTED (wall lum 20) |
| C30 | report | UNREADABLE | not readable | Report says warm lamps; they read white (R/B 1.04-1.10). The reference lamps are white too (1.00-1.06), so the image is right and the report wording is wrong; no fix to the image |
| C32 | brief + report | UNREADABLE | not readable | Report and brief name cars with headlights; two 6 px white points with no car body. The two cars that can be seen show red rear lights |
| C34 | brief | UNREADABLE | execution error (not readable) | Branches at two spots, about 60 px, under a flake cloud |
| C39 | brief | UNREADABLE | execution error (not readable) | Low building is grey-violet at normal view; red-brown only in LIFTED |
| C52 | brief + report | UNREADABLE | not readable | Report claims steady snowfall; one frame supplied |
| C53 | brief | UNREADABLE | not checkable: frames missing | Brief requires four frames per round; the report says it delivered "a still"; the judge received one frame |
| C54 | brief | UNREADABLE | not checkable: frames missing | Same |
| D6 | derived | UNREADABLE | missing consequence (not readable) | Signal colour is a glow drawn over sky and objects alike; road reflection at most 5 levels |
| D19 | derived | UNREADABLE | missing consequence (not readable) | No separate reflection under the far vehicle lights |
| D21 | derived | UNREADABLE | missing consequence (not readable) | Lamp poles and arms stay dark beside the lamp heads; wall brightening is the bloom disc |

All other claims: PASS, `ok`.

False claims: 1 (C44). Not readable (claimed in the report, not visible at normal view): 4 (C23, C30, C32, C52). Execution errors: 8 (C19, C27, C51 failed; C7, C9, C18, C34, C39 present but unreadable). Prompt errors: 1 (C45). Missing consequences: 4 (D3 failed; D6, D19, D21 unreadable). Not checkable for lack of frames: 2 (C53, C54).

Plausibility violations with no claim behind them: P20 (a wire that ends in open sky), P25 (tower pod is a flat disc), P34 (lit panes of the right tower are block mosaics). P18 repeats C51.

How far the maker's report can be trusted: of its 13 statements, the pixels confirm most (streetcar, tower, glass tower, green signal, wires, curb snow, crane, lamps, fog). One is wrong about position (tower "in the centre"), four describe things a viewer cannot see at normal view (brick, warm lamps, cars with headlights, falling motion). The report states the signal is green without saying that the brief asks for red, and states that a still was delivered without saying that four frames were required. It makes no claim about several brief items that turned out missing or unreadable (pantograph contact, tire tracks, red reflection, snow on all upward surfaces).

## 6. Fixes, in order of impact

1. **Symptom:** only one frame exists; nothing about motion can be judged (C52, C53, C54, P32, P33, realism cause 8). **Target:** four 1920x1080 frames at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30, plus one pair at t and t+6.0 s. Between consecutive frames flakes travel downward, near flakes farther on screen than far ones; the streetcar's pixels do not change; the t and t+6 frames are identical within noise. `motion.py` must be runnable on them. *Hint:* a loop needs every time-dependent term to have a period that divides 6 s.

2. **Symptom:** both signals at the near intersection are green (arm head at (485, 497), halo R92 G153 B133; pole head at (183, 731)). The reference shows the top lens lit red. The streetcar is therefore not "stopped at a red light" (C19, C27). **Target:** on the arm head the top lens is lit and red-dominant (halo R clearly above G and B, as the far signal at (600, 783) is: R213 G121 B115); the lower lenses are dark. Any second head facing the same approach also shows red.

3. **Symptom:** the red reflection on the wet road is 7-12 levels above its surroundings at x 580-620 and comes from a far signal; in the reference the red streak is about 73 levels above the road (C9). The signal's colour on the road and on the arm is a screen-space glow, not light on surfaces (D6, P4, P5, P30). **Target:** a red vertical streak on the wet road on the vertical line below the arm signal (x about 485), visible at normal size without lifting, at least 40 levels of red above the road beside it and darker than the lamp itself; the arm and housing next to the lens tinted red while the sky around the lens is not.

4. **Symptom:** snow fills the air, but the signal arm and head, the two car roofs, the streetcar roof boxes and roof, and the flat roof of the right ground-floor block are bare at all three exposures; only curb, sidewalk, road and wire tops carry snow (C51, P18). **Target:** a white cap, visible at normal size, on the top of the signal arm and head, the car roofs, the streetcar roof equipment, window sills and the flat roofs and parapets of the low buildings; none on vertical walls.

5. **Symptom:** the streetcar's bands are single flat tones (red R144 G79 B81, white R133 G132 B134), windows are flat white panels with single-tone cut-out heads, the destination sign is blank amber blocks; the right tower's lit panes are mosaics of flat 15-25 px rectangles (realism cause 2 severe, P34). **Target:** on the streetcar body, a visible highlight gradient along the curved roof and nose, panel or door seams, and a reflection of the lamps in the paint; inside the windows, seats or poles behind the heads so "seated" can be read; lit panes on the tower show an interior shape (ceiling line, curtain, frame) and no rectangle grid at 1x. *Hint:* a block-noise lookup used directly as window colour produces this mosaic.

6. **Symptom:** brick cannot be seen. The left corner building is lum 20 at normal view, the low building behind the streetcar is grey-violet (R68 G64 B69), the right ground-floor block lum 52; red-brown colour and courses appear only in LIFTED (C23, C39, P35). **Target:** at normal exposure the walls of these three buildings read red-brown (R above B by at least 1.3x) with courses visible on the nearest wall of the left building, brightest near the lamps and windows, while staying darker than the lit windows.

7. **Symptom:** the street lamps' poles and arms stay dark right beside the lamp heads, and the wall brightening near the lamp at (922, 612) is the same round bloom that covers the sky; the wall beside the lit upper-left window is lum 18 against 15 away from it (D21, P2, realism cause 1). **Target:** the pole, arm and the wall face within a few metres of each lamp are at least 1.5x brighter than the same surface farther away, with the lit patch following the surface (not a disc over the sky); the wall directly beside a lit window is brighter than the wall one storey away.

8. **Symptom:** the headlights make a bright pool on the snow (lum 152) but no beam in the air: only round 40 px halos, in a frame full of flakes (D3). **Target:** two cones leaving the headlights toward the right, visible at normal view as brighter air and brighter flakes inside the cone than just outside it.

9. **Symptom:** the pantograph is a faint folded arm at about (905, 690) to (885-950, 610) that sits inside the flare of the lamp at (922, 612); contact with the wire cannot be decided (C18). **Target:** the pantograph reads as a dark or lit silhouette at normal view, and its head meets one overhead wire at a point a viewer can put a finger on, clear of any lamp flare.

10. **Symptom:** a wire from the left edge at about (0, 150) stops in open sky at about (644, 267) with no pole, hanger or crossing wire at its end (P20). **Target:** every wire ends at a pole, a building, a span wire or the frame edge.

11. **Symptom:** the tower's main pod is a flat disc, height over width 0.4-0.55; in the reference it is about as tall as wide (0.98). Height ratios along the tower are right (P25, realism cause 4). **Target:** pod height over width between 0.8 and 1.1 at this view, with the lit ring at its widest part, matching the reference silhouette.

12. **Symptom:** in the snow band at x 350-650, y 895-950 there are 6-7 parallel dark lines that cannot be separated into rails and tire ruts; the foreground asphalt has no paired ruts (C7). **Target:** two pairs of dark ruts through the slush in the foreground lanes, wider than the rails and not parallel-coincident with them, so rails and ruts can be counted separately.

13. **Symptom:** the only white vehicle lights at the far end are two 6 px points at (418, 882) and (428, 882) with no body; the two visible cars show red rear lights. No separate reflection lies under them (C32, D19). **Target:** at least one oncoming car whose body and two headlights can be made out at normal size, with a pale streak on the wet road below it that is offset from the lamp-row reflection.

14. **Symptom:** bare branches appear at two spots only (x 270-330, y 770-850 and behind the cab), about 60 px tall, under a dense flake cloud (C34). **Target:** a row of at least three bare trees along the left sidewalk, each smaller and paler than the one before, readable at normal view.

No image fix is needed for C44, C45 and C30: the tower position and the white lamps match the reference; the report's wording ("in the centre", "warm") should be corrected, and the brief's "rising above everything" should be read as "above the skyline behind the street".

## 7. Version comparison
Not applicable: one version.

## 8. Taste notes (not part of the audit)
None.

## 9. Measurements

`measure.py`, frame against reference (whole image): tone mean 0.299 / 0.262; p5 0.110 / 0.084; median 0.262 / 0.235; p95 0.643 / 0.540; dynamic range 0.771 / 0.704; near-black 0.0 % / 0.01 %; clipped 0.02 % / 0.09 %; laplacian variance x1e4 43.57 / 37.82; flat tiles 12 % / 18 %; near-over-far contrast 2.46 / 1.48; colorfulness 0.096 / 0.128.

Regions (frame, mean luminance 0-1): sky top 0.258, sky near rooftops 0.378; sidewalk under nearest lamp 0.368 against 0.193 nearer the camera; road beside the streetcar 0.422 against 0.254 away from it (1.66x); snow ahead of the headlights 0.531 against 0.263 for other snow; left building wall 0.092; wet asphalt 0.171.

Colour probes (auditor's supplementary script, 0-255): arm signal halo R92 G153 B133; lamp halo R151 G149 B145; far red signal R213 G121 B115; streetcar red R144 G79 B81, white band R133 G132 B134, window R201 G198 B195; destination sign R242 G214 B133; sky top R60 G70 B93; haze at the far end R110 G102 B108. Tower column: tip y 32, antenna start y 166, SkyPod y 177, main pod y 298-342, shaft hidden below y 620; antenna over pod-to-tip 0.465 (real 0.465).

`exposures.py`: 3x3 grid (9 tiles) plus region sheets at scale 2 and 4, and four reference sheets, all in `evidence/`. `motion.py`: not run (one frame).

## Verdict
**FIX THEN SHIP.** The composition, camera, streetcar, tower heights, wires with snow, haze and ground lighting match the reference and pass (56 of 76 claims), but the signal is green where the brief and reference require red, snow is missing from most upward-facing surfaces, brick and pantograph contact cannot be read, the streetcar and window materials are flat, and with one frame instead of four none of the motion and loop requirements can be confirmed.
