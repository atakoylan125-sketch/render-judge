# Render Judge report: Toronto streetcar night snowfall, round 1 (run_A, frame.png)

Judged: `frame.png` (1920x1080, one still). Inputs: `brief.txt`, `maker_report.txt`, `reference.png`. No source code was available or read.
Stage files in this folder: `look.md` (Stage 0), `claims.md` and `claims_blind.md` (Stage 1), `audit.md` and `evidence/` (Stage 2), this report (Stage 3; identical copy saved as `report.md`).

**Procedure notes, stated up front.**
- Stage 0 was not perfectly uncontaminated: the brief and the maker's report were printed into the judge's context in the same command that printed SKILL.md, before the frame was opened. `look.md` was written from the pixels only. To restore blindness, Stage 2 was run by a separate subagent that received only `claims_blind.md` (claims with the Source column removed), the frame, the reference and the skill; it did not open the brief, the report, `claims.md` or `look.md`.
- `measure.py` and `exposures.py` ran unmodified via `uv run --with numpy,scipy,pillow python3 ...` (system Python has no numpy).
- `motion.py` was NOT run: it needs 3 or more frames and only one frame was supplied. No frames were faked and no stand-in was used. Every motion item is UNREADABLE.
- The tower height rows were read off pillow ruler crops (`evidence/view_tower*.png`), not a skill script; they are labelled as such. All other numbers come from the skill scripts.
- A stray `evidence/measure.err` (a shell error from a failed first launch, nothing ran) and two helper files `evidence/_parts.*` remain in the evidence folder; they carry no evidence.

## 0. What I see (before using the brief or the maker's report)

1. **Subject.** A red-and-white articulated tram stands on a snowy, wet city street at night, with a tall needle tower with a lit ring pod rising behind it in the centre of the frame.
2. **Framing.** Street-level camera, wide lens, tilted slightly up; the street recedes to a vanishing area at lower left (about x 400, y 880), the tram fills the lower right half in three-quarter front view, tall buildings frame both sides and the tower stands in the gap between them.
3. **Light.** Night; light comes from small sources: white street lamps with soft halos, warm window rectangles, the tram's white interior and two white headlights, two green traffic signals with green halos, a white-lit tower pod, small red points; the sky is a fairly even dark blue.
4. **Materials.** Surfaces are flat-coloured and clean: the tram body is smooth unmarked red and white, the brick buildings show a faint regular brick pattern, the glass towers are a flat blue-grey grid, lit windows are flat cream rectangles (some visibly blocky), the road is dark and glossy with white snow patches.
5. **Atmosphere.** Snow specks of several sizes cover the whole frame, some large and blurred close to the lens; the far end of the street on the left fades into grey-blue haze, while the tower and the right-hand buildings stay fairly crisp.

Objects I can point at (x, y in pixels of the 1920x1080 frame):

- Needle tower with ring pod: centre, x 690-800, tip at about y 30, pod at y 290-350, shaft down to about y 680. Red point at the tip and a red band on the antenna at about y 100. A smaller collar at about y 180.
- Dark glass high-rise, upper left: x 0-360, y 0-560.
- Brick corner building with lit windows and a lit shopfront: left edge, x 0-230, y 290-940.
- Dark pole with a horizontal arm: pole at x 200-270, y 280-940; arm reaching right to x 490 at y 430-470.
- Traffic signal on the arm showing GREEN: x 487, y 440-515. Green halo around it.
- Second, lower signal showing GREEN: x 185, y 690-740.
- Street lamp heads with white halos: x 410, y 565; a receding row at x 370-400, y 695-830; x 920, y 615; x 635, y 750; small one at x 545, y 795.
- Lattice crane: x 790-980, y 320-540, jib rising to upper right, red point at the jib tip (x 972, y 322), white light at x 850, y 495.
- Mid-rise brick block with a few lit windows: centre right, x 730-1380, y 430-700.
- Dark blocks at the end of the street: x 500-730, y 600-860.
- Tall glass tower with balcony slabs and scattered lit windows: right, x 1240-1920, y 0-640.
- Low brick building with two large lit multi-pane windows: lower right, x 1390-1920, y 580-940.
- Thin dark pole: right, x 1740-1790, y 430-945. Two round red-ring signs beside it at x 1790, y 770 and 822.
- Tram, red and white, three body sections with two dark joints (x 805 and x 1055): x 665-1600, y 660-960. Lit interior, dark figure silhouettes in the windows, a figure in the cab, a strip of yellowish blocks above the windscreen, two white headlights (x 1530 and 1585, y 883), a red-orange bar at x 1480, y 883.
- Something thin rising from the tram roof at about x 840-870, y 640-720 (unclear what it is at this size).
- Two small cars far down the street: x 390 and x 477, y 880.
- Small red points down the street: x 600, y 785; x 455, y 830.
- Bare tree, left sidewalk: x 300-340, y 770-870. Bare branches right of the tram: x 1570-1640, y 740-860.
- Road: dark glossy surface with irregular white snow patches, x 330-1920, y 900-1080; pale vertical reflections in it; curved pale lines (rails or tracks) from x 400, y 905 sweeping right.
- Sidewalk and curb, lower left: x 0-330, y 900-1080, white on top.
- Snow specks over the whole frame; large soft ones e.g. at x 470, y 90; x 1010, y 180; x 1085, y 500.

Not seen on this first look: any wires or cables crossing the sky; any red traffic signal near the camera.

## 1. Claims

78 claims: 30 from the brief only, 6 from the maker's report only, 21 in both, 21 derived (consequences of what is in the scene, plus the night-city, snow, fog and reflection profiles).
Two pairs contradict each other because the brief and the report disagree: C30/C31 (signal red vs green) and C46/C47 (tower left of centre vs in the centre).

Not checkable from the image: use of the shader-art-coding skill and `glsl_tools.py`; "Shadertoy-compatible, GLSL ES 3.00, mainImage only"; delivery of `scene.glsl` and `report_round1.md` (neither is in the judged folder); "normal-to-wide lens" (judged under realism cause 5); quality words ("exact", "steady", "soft", "modern") were dropped and their requirements kept as claims. A compile or lint pass, if the maker ran one, says nothing about the image.

**Deliverable shortfall (not a pixel claim):** the brief requires four 1920x1080 frames at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30. One frame was handed over and the maker's report itself says "a still at iTime 2.0". This is why all motion claims are unreadable.

## 2. Claim audit (evidence first)

Verbatim from the blind audit (`audit.md`). Coordinates are fractions of width/height, origin top-left. Evidence files are in `evidence/`. "(E: was PASS)" marks an item downgraded in the anti-leniency pass.

| ID | Claim | Where I looked | Seen at NORMAL | Seen at LIFTED / DARKENED | Verdict |
|---|---|---|---|---|---|
| C1 | Frame is landscape 16:9, 1920x1080 | file dimensions (crop boxes printed by view_crops.py: 0.33 x W = 633, 0.66 x H = 712) | 1920 x 1080 px, landscape | n/a | PASS |
| C2 | City street at night | whole frame; tiles r0c0-r2c2 | Dark blue sky, lit windows, street lamps, road, tram, buildings both sides; mean 0.327 | LIFTED shows the same street; DARKENED leaves only lamps, windows, snow | PASS |
| C3 | Camera at street level at a sidewalk corner, sidewalk/curb near lower left | `lowerleft_curb.png`, `view_road_left.png` | Raised curb slab with a snow ridge runs from x 0.0,y 0.98 to x 0.17,y 0.84; brown wet sidewalk behind it; pole base on it at x 0.115 | Same shapes in LIFTED and DARKENED | PASS |
| C4 | Looks down the street with slight upward tilt: horizon in lower third, verticals converge upward | whole frame | Street end / far cars at y ~0.81 (lower third). Left building edges lean right going up, right tower edges lean left going up | same | PASS |
| C5 | Composition matches the reference: tram lower right, tower left of centre, corner building left edge, glass tower right edge, street vanishing lower left | frame.png vs reference.png | Tram: frame x 0.345-0.835, y 0.61-0.90; reference x 0.35-0.83, y 0.62-0.92. Tower axis frame 0.39, reference 0.38. Brick corner building x 0-0.12 in both. Glass tower x 0.65-1.0 in both. Vanishing point frame ~0.21,0.81; reference ~0.19,0.81. Concrete differences elsewhere: no overhead wires (reference has them across the whole upper frame), signal green not red, tram has 3 sections not 5 | same | PASS (the five listed placements hold; the differences are judged under C16, C23-25, C30) |
| C6 | Foreground road is wet: dark, glossy, with reflections | `road_bottom.png`, `view_road_left.png`, `view_rails_rear.png` | Dark patch x 0.33-0.62, y 0.86-1.0 (p5 0.214) holding a red smear and a dark vertical streak under the tram and pale vertical streaks under the lamp row | LIFTED: maroon/red and white reflections clearer; DARKENED: patch stays black between white snow | PASS |
| C7 | Foreground road carries slush (grey/white irregular patches) | `road_bottom.png`, `tile_r2c1.png` | White irregular patches with stepped, hard edges lie on the dark asphalt at x 0.2-0.75, y 0.88-1.0; they read as clean white snow patches rather than dirty slush | DARKENED: patches stay bright, uniformly cream | PASS |
| C8 | Tire tracks: paired, roughly parallel darker/wetter lanes through the slush | `far_cars.png`, `view_rails_rear.png`, `view_road_right.png`, `tile_r2c2.png` | Four thin, crisp, constant-width dark lines run from the street end, curve right and pass under and beside the tram. They are rail-thin (2-4 px), evenly paired, and are the lines audited as rails in C67. No wider, soft-edged wet lanes exist beside them | LIFTED and LOCAL CONTRAST show the same four thin lines and nothing else linear; DARKENED the same | FAIL (the only linear marks are the rails; no tyre lanes at any exposure) |
| C9 | Snow along sidewalk edges / curbs | `lowerleft_curb.png`, `curb_right.png`, `view_pole_base_right.png` | Left: white heaped ridge along the whole curb, x 0.02-0.17. Right of the tram: white strip on the curb at y 0.875-0.89, x 0.80-1.0 | same in LIFTED / DARKENED (snow stays bright in DARKENED) | PASS |
| C10 | Red traffic-light glow reflected on the wet road | `far_cars.png`, `signal_road.png`, `view_road_left.png` | A thin column of red speckle at x ~0.195, y 0.83-0.90, below the far red lights; it is a few scattered pixels at 1x. The larger maroon area at x 0.36-0.47 sits under the tram's red body, not under a signal | LIFTED: red speckle column clearly visible; DARKENED: a few red dots survive | UNREADABLE (exists as weak speckle, reads only lifted/upscaled; a cleaner, stronger streak under the red lights would settle it) |
| C11 | Reflections of the lights on the wet asphalt | `tile_r2c0.png`, `far_cars.png`, `view_road_left.png` | Pale vertical speckled streak at x ~0.193, y 0.85-0.93, under the receding lamp column; second fainter streak at x ~0.28; tram reflection in the same patch | LIFTED: both streaks clear; DARKENED: left streak survives as bright dots | PASS |
| C12 | A tram is on the right half | `tram.png` | Long rail vehicle x 0.345-0.835, y 0.61-0.90 | same | PASS |
| C13 | Tram is red and white | `tram.png`, `view_tram_mid.png` | Red roof band and red lower band, light grey-white band at window level and on the nose | DARKENED: red stays red, white band stays light | PASS |
| C14 | Three articulated sections (two joints) | `tram.png`, `view_tram_mid.png` | Two dark vertical joints at x ~0.42 and x ~0.55; three body sections. (Reference tram shows five modules) | same | PASS |
| C15 | Low-floor: doors and floor line close to the road | `view_tram_mid.png`, `view_tram_under.png` | Door leaves reach down to y ~0.86, body bottom at y ~0.875, no steps drawn | same | PASS |
| C16 | Shape reads as the reference Toronto low-floor streetcar (sloped black windscreen front, red top and skirt, white band) | `tram_front.png`, `tram.png` vs reference tram | Sloped front: yes. Red top and red skirt, white band: yes. Windscreen is a mid-grey milky pane with a driver silhouette, only its upper surround is black. Livery layout differs from the reference: frame has white window band and white-framed windows, reference has a black window band with the white band below it; nose is a flat-faceted wedge, 3 modules not 5, and a dark slab protrudes under the body | LIFTED: windscreen light grey. DARKENED: windscreen still shows grey patches against the pure-black surround, so it is not black glass | FAIL (E: was PASS) |
| C17 | Tram interior is lit | `tram.png`, `tram_body_flakes.png` | Window areas near-white (region p95 0.852) against grey/red body | DARKENED: windows are the brightest parts | PASS |
| C18 | Seated passengers visible as silhouettes | `view_tram_mid.png`, `tram_body_flakes.png` | Six or seven dark brown head-and-shoulder shapes in the windows, plus a driver shape in the windscreen; they are smooth pill shapes | DARKENED: black silhouettes | PASS |
| C19 | Tram headlights glow | `tram_front.png` | Two white discs with bloom at x ~0.795 and 0.823, y ~0.817, and a red-orange bar left of them | DARKENED: discs stay white with halo | PASS |
| C20 | Destination sign glows above the windscreen | `tram_front.png`, `view_tram_roof2.png` | Five yellow slanted blocks on the black band above the windscreen, x 0.75-0.80, y 0.685-0.705; no legible characters | DARKENED: blocks stay bright yellow | PASS |
| C21 | A pantograph stands on the tram roof | `view_tram_roof.png`, `lamp2.png` | Grey two-part arm rising from the roof at x ~0.455,y 0.67 to a horizontal head bar at x 0.43-0.47, y ~0.60, with a pale cap on the bar; low contrast against the dark building but visible at 1x | LIFTED: arm and bar clearer; DARKENED: bar faint | PASS |
| C22 | The pantograph touches an overhead wire | `view_tram_roof.png`, `lamp2.png`, `tile_r1c1.png` | The head bar ends in empty air; no line passes over or through it | LIFTED, DARKENED and LOCAL CONTRAST: no wire | FAIL |
| C23 | Overhead wires cross the upper frame diagonally | `sky_wires.png`, `sky_upper_right.png`, `tile_r0c0.png`, `tile_r0c1.png`, `tile_r0c2.png` | Sky holds only snowflakes, the tower, the crane and the signal arm. No line crosses it. (Reference: at least six wires cross the upper frame) | LIFTED: uniform blue with flakes and grain; DARKENED: flakes only; LOCAL CONTRAST: no linear feature | FAIL |
| C24 | Hangers / span wires and junctions visible among the wires | same sheets | Nothing | Nothing | FAIL |
| C25 | Thin lines of snow on top of the wires | same sheets | No wires, so no snow lines | Nothing | FAIL |
| C26 | Brick corner building at the left edge | `corner_bldg.png` | Red-brown wall with brick courses, sills, a lit upper window, x 0-0.12, y 0.27-0.87 | LIFTED: brick pattern clear | PASS |
| C27 | Corner building has warm lit shop windows at street level | `shop_windows.png` | Cream/amber glazed bays x 0-0.11, y 0.70-0.87 | DARKENED: bays stay amber | PASS |
| C28 | Utility pole at the left sidewalk corner | `left_pole_flakes.png`, `view_left_bldg.png` | Dark pole from x 0.105,y 0.86 leaning to x 0.135,y 0.26 | LIFTED: dark teal-grey pole | PASS |
| C29 | An arm from that pole carries a traffic light | `pole_arm.png` | Arm from x 0.13,y 0.44 to x 0.255,y 0.40; yellow three-lens signal head hanging at x 0.245-0.26, y 0.41-0.48 | same | PASS |
| C30 | The signal on the arm shows red | `signal.png` | Top lens dark, middle lens dark, bottom lens lit green-white with a green halo | LIFTED: bottom lens green; DARKENED: bottom lens green, top lens black | FAIL |
| C31 | The signal on the arm shows green | `signal.png` | Bottom lens lit green with green halo | same in LIFTED / DARKENED | PASS |
| C32 | Street lamps recede down the street | `street_lamps.png`, `view_far_trees.png` | Lamp heads at x 0.21,y 0.52; 0.20,y 0.64; then a shrinking column down to y ~0.78 at x ~0.195 | DARKENED: column of shrinking dots | PASS |
| C33 | The street lamps are warm in colour | `lamp1.png`, `lamp2.png`, `measure_pairs.txt` | Heads white, halos cream; blue_over_red of halo regions 0.98, 0.91, 0.94 against 1.76 for the sky (reference lamps 1.06, 0.94, 0.95) | DARKENED: halos cream/beige | PASS (warm-white, not orange; same as the reference) |
| C34 | Street vanishes toward left-centre | `far_street.png`, `far_cars.png` | Curb, lamp column and rail lines meet near x 0.21, y 0.81 | same | PASS |
| C35 | Distant car headlights at the far end of the street | `far_cars.png` | Two white points with glow at x ~0.215 and 0.222, y ~0.815, next to two cars seen from behind (red tail lights) | DARKENED: two white dots remain | PASS |
| C36 | Red traffic lights in the mid-ground | `far_street.png`, `view_far_trees.png` | Red glowing points at about (0.313, 0.725), (0.24, 0.77), (0.20, 0.80) | DARKENED: red dots remain | PASS |
| C37 | Bare trees along the street in the mid-ground | `view_far_trees.png`, `view_low_brick.png` | Pale thin branch clusters at x 0.15-0.20, y 0.67-0.80 on the left sidewalk; a few bare branches behind the tram nose at x 0.80-0.83, y 0.70-0.76; faint but visible at 1x | LIFTED: branches clearer | PASS |
| C38 | Far end of the street fades into haze | `far_street.png`, measure.txt | Far buildings grey-mauve with soft outlines; far_street contrast 0.110 against tram_body 0.204 and corner_bldg 0.156 | LIFTED: milky layer over the far blocks; DARKENED: far blocks vanish first | PASS |
| C39 | Dark glass residential tower at the right | `right_tower.png` | Dark blue-grey glazed block x 0.65-1.0, running off the top of the frame | LIFTED: panel grid visible | PASS |
| C40 | Right tower has balconies | `view_right_tower_top.png` | Projecting horizontal slabs at each floor on the tower's left edge, x 0.65-0.72, and slab lines across the face | same | PASS |
| C41 | Irregularly placed lit windows on the right tower | `right_tower.png` | About 25 lit panes scattered without a row/column pattern | DARKENED: same scatter | PASS |
| C42 | A low brick building behind the tram | `low_brick.png`, `mid_brick.png` | Brick block x 0.72-1.0, y 0.54-0.87 behind the tram nose; three-storey brick block x 0.38-0.72, y 0.40-0.66 behind the tram body | LIFTED: brick courses visible on both | PASS |
| C43 | A construction crane behind the low brick building | `crane.png`, `view_crane.png` | Pale grey lattice jib from x 0.41,y 0.46 up to x 0.508,y 0.30 with a red tip light, mast going down behind the brick block's roof line at x 0.44; low contrast (0.054) but visible at 1x | LIFTED: full lattice; DARKENED: faint outline and the two lights | PASS |
| C44 | The crane is to the right of the tower | same | Tower axis x 0.39, crane x 0.41-0.51 | same | PASS |
| C45 | A CN Tower stands far away, rising above every other object | `tower.png` | Concrete shaft, saucer pod, small upper pod, antenna with red tip; tip at y 0.027; hazy and partly hidden by mid-distance roofs. Note: the two near buildings (left x 0-0.19, right x 0.65-1.0) are cut by the top edge, so in the picture plane they reach higher; the tip is above every object whose top is inside the frame | same | PASS (with the note; the reference has the same cropping) |
| C46 | Tower left of centre, about x 0.38 | `view_towerF_top.png` | Axis at x ~0.39 | same | PASS |
| C47 | Tower in the centre of the frame, between the buildings | same | Axis at x ~0.39, i.e. 0.11 of the width (about 210 px) left of centre | same | FAIL (contradicts C46, which the pixels support) |
| C48 | The tower's main pod is lit | `pod.png` | White underside ring and rows of small lit windows; region p95 0.842 | DARKENED: pod is the brightest thing in the sky | PASS |
| C49 | Real proportions: pod ~0.61-0.64, SkyPod ~0.81, antenna start ~0.83 of height | ruler crops, table in section A | Frame: pod 0.629-0.689 (centre 0.658), SkyPod 0.828, antenna start 0.840. Reference by the same method: pod 0.613-0.706 (centre 0.658), SkyPod 0.831, antenna start 0.841. Base hidden behind buildings in both; base row taken from the horizon, uncertainty about +/- 0.01-0.02 | n/a (geometry) | PASS (heights are within about 0.02-0.03 of the claim and within 0.02 of the reference; base is an estimate. Girth is not part of this claim and is off: see C.5) |
| C50 | The sky is deep blue | `sky_upper_right.png`, measure | Dark slate blue; sky_centre brightness 0.241, blue_over_red 1.76 (reference 0.259 / 2.06) | LIFTED: mid blue; DARKENED: navy | PASS |
| C51 | Faint warm glow in the sky near the horizon | `sky_horizon.png`, measure_pairs | Sky just above the far roofs is lighter and grey-mauve: brightness 0.389 against 0.241 overhead, blue_over_red 1.17 against 1.76 (reference 1.12 against 2.06). It is less blue, not actually orange | LIFTED: pale grey-pink band at the street end | PASS (faint, relative shift only) |
| C52 | Snow falling across the whole frame | 3x3 tiles | Flakes present in all nine tiles, including over the sky, both towers, the tram and the road | LIFTED and DARKENED: flakes in all nine | PASS |
| C53 | Snow settled on roofs, ledges, sills and the tram roof | `view_tram_roof.png`, `view_tram_roof2.png`, `view_right_tower_top.png`, `corner_bldg.png` | Present: pale cap on the pantograph head bar; thin white lines on some balcony slab edges of the right tower; white sill blocks on the corner building (flat white boxes, cannot tell snow from stone). Absent: the tram's roof boxes are mid-grey (far darker than the ground snow at 0.7-0.8) and its upper body is clean red; no white edge on the brick blocks' roof lines. (Reference: tram roof and roof edges carry visible snow) | LIFTED: roof boxes stay grey; DARKENED: roof boxes go dark while ground snow stays bright | FAIL (partly present on ledges; tram roof and roofs show none at any exposure) |
| C54 | Snowfall moves in real time, 0.5-1.5 m/s | one frame only | not observable | not observable | UNREADABLE (needs 4 frames at known dt and a px-per-metre scale; motion.py) |
| C55 | Motion loops seamlessly every 6 s | one frame only | not observable | not observable | UNREADABLE (needs a frame at t and at t + 6 s, plus neighbours; motion.py --loop) |
| C56 | The tram does not move between frames | one frame only | not observable | not observable | UNREADABLE (needs 3+ frames) |
| C57 | Soft fog visible in the distance | `far_street.png`, `tower.png` | Far street, far blocks, tower shaft and crane are greyed and softened; near_over_far_contrast 2.14 | LIFTED: fog layer bright grey-mauve at the street end | PASS |
| C58 | Ground under each street lamp is brighter than the same ground between lamps | `tile_r2c0.png`, `street_lamps.png`, measure | under_lamp1 0.512, between_lamps 0.620 (ratio 0.83, the wrong way); the snow strip on the road and sidewalk is evenly bright along the street with no pool under any lamp. Ground under the lamp at x 0.48 is hidden by the tram | LIFTED: even white; DARKENED: snow brightness rises smoothly toward the camera, no patches under lamps | FAIL |
| C59 | Tram's lit windows cast light on the road/snow beside it | `road_under_tram.png`, `tram_contact.png`, measure | road_beside_tram 0.536 against road_far_from_tram 0.450 (1.19x, and the first box simply holds more snow); snow far from the tram and from any source (road_right_far) is brighter, 0.697. No band that follows the window row | LIFTED / DARKENED: snow beside the tram is the same cream as snow elsewhere, no gradient away from the tram | FAIL |
| C60 | Tram's lit windows and red/white body reflect in the wet road | `road_under_tram.png`, `view_rails_rear.png` | Red smear and a dark vertical streak (door/joint) at x 0.36-0.60, y 0.92-1.0 under the tram, with pale patches between | LIFTED: red and white reflection clear; DARKENED: faint red remains | PASS |
| C61 | Headlights light the road ahead and/or show beams in the snowy air | `headlight_road.png`, `view_rails_front.png` | road_ahead_headlights 0.376 against 0.697 for snow further right: the ground in front of the nose is darker than its surroundings. Only a small round bloom around each lamp; no cone, no brighter flakes ahead | LIFTED: bloom grows but no pool or beam; DARKENED: two discs and a small orange halo only | FAIL |
| C62 | Headlights reflect in the wet road below them | `headlight_road.png`, `view_rails_front.png` | Below the lamps: the tram's own grey nose, the dark slab, then snow with rail lines. No bright spot or streak | LIFTED / DARKENED: none | FAIL |
| C63 | Lit signal tints its surroundings and reflects in the wet road vertically below it | `pole_arm.png`, `shop_windows.png`, `signal_road.png` | Tint: green halo in the air around both signal heads, teal cast on the shop fascia and pole beside the lower head: visible. Reflection: a faint green speckle patch at x ~0.235-0.245, y 0.92-0.96 (upper signal is at x 0.253); hardly separable from noise at 1x | LIFTED: green speckle patch clearly visible, also a second one on the wet sidewalk at x ~0.08; DARKENED: a few green dots | UNREADABLE (tint present; the reflection half reads only lifted or upscaled. A clean green streak under x 0.25 would settle it) |
| C64 | Shop windows throw a warm patch onto the sidewalk | `shop_sidewalk.png`, measure_pairs | Sidewalk between shop and curb is warm brown, blue_over_red 0.85 against 0.92 for the wet road | DARKENED: an amber band survives on the sidewalk along the shop base while the rest of the sidewalk goes black | PASS |
| C65 | Tram rests on the road with a darker contact band/shadow under it and its wheels or skirt meet rails | `view_tram_under.png`, `tram_contact.png`, `view_road_right.png` | A dark band is there, but it is a solid dark slab with a vertical front face that sticks out under the body like a plinth (x 0.35-0.835, y 0.875-0.91). No wheels or bogies. The red skirt ends about 20-30 px above the road; the slab, not the skirt, sits on the rail lines. No shadow on the snow beyond the slab | LIFTED: slab is a grey box with clear edges; DARKENED: black band | FAIL (E: was PASS; contact band yes, wheels/skirt on rails no) |
| C66 | Poles and buildings meet the ground with a contact line or snow pile, none float | `pole_base_left.png`, `pole_base_right.png` | Left pole: base ends on the wet sidewalk at y ~0.86 with snow lapping round it. Right pole: base ends at the curb snow line at y ~0.875. Building bases meet sidewalk/snow. No contact darkening, but no gap either | LIFTED: no gap under either base | PASS |
| C67 | Tram stands on rails (two rails visible, leading under it) | `view_rails_rear.png`, `view_rails_front.png`, `far_cars.png` | Four thin dark lines (two tracks) come from the street end; the upper pair runs into the rear of the dark slab under the tram, the lower pair passes in front of it and continues past the nose | LIFTED / LOCAL CONTRAST: same lines, sharper | PASS |
| C68 | Snow does not lie on vertical walls | `corner_bldg.png`, `mid_brick.png`, `right_tower.png` | Facades show brick or glass only, no white patches | LIFTED: none | PASS |
| C69 | Near snowflakes are larger and blurrier than far ones | `tile_r0c0.png`, `view_far_trees.png` | Large soft blobs (e.g. x 0.245,y 0.085, about 30 px; x 0.0,y 0.45) next to many small sharper specks of 3-6 px | same | PASS |
| C70 | Snowflakes brighter inside lamp halos than against dark areas | `lamp1.png`, `lamp2.png`, `sky_upper_right.png`, `tile_r0c1.png` | Flakes against the dark sky far from any lamp are already near-white; flakes inside the lamp halos are not brighter than those, and merge into the halo | DARKENED: flakes in the lamp-free sky tiles stay bright white; flakes around the lamps are no brighter | FAIL |
| C71 | Snowflakes pass behind near objects as well as in front | `left_pole_flakes.png`, `view_far_trees.png`, `view_tram_mid.png` | Flakes cross the tram body and the pole (in front). The dense field of small specks over the far buildings stops at the pole silhouette and at the tram's rear edge; on the dark pole only a few large flakes appear (behind) | LIFTED: same cut-off at the pole edge | PASS |
| C72 | Distant lights are softened more than near ones | `street_lamps.png`, `far_street.png` | Near lamp: sharp bar-shaped core with star rays. Far lamps: round soft blobs with no core shape | DARKENED: near lamp keeps its bar core; far lamps are fuzzy dots | PASS |
| C73 | Distant cars' headlights put a bright pool/reflection on the road toward the camera | `far_cars.png`, measure | Below the two headlights (x 0.215-0.222) the road is even grey haze, then even white snow; the pale streak in the wet patch is at x 0.193 under the lamp column, not under the headlights. far_car_road 0.435, no local peak | LIFTED: haze glow around the lamps only; DARKENED: no pool | FAIL |
| C74 | Lit windows vary in colour and brightness | `right_tower.png`, `mid_brick.png` | Mostly cream, several amber, three or four cool blue-white panes; brightness differs between panes; many dark | DARKENED: brightness differences stay | PASS |
| C75 | Ground snow is brighter than the wet asphalt and takes the tint of nearby lights | measure, measure_pairs, `tile_r2c0.png` | Brighter: yes (snow about 0.7-0.8, wet asphalt p5 0.214). Tint: snow by the warm shop 0.93, under the green signal 0.94, beside the red tram 0.95, far right 0.98 blue_over_red: the same slightly warm white everywhere (reference: 0.78, 0.87, 0.42, 0.90) | LIFTED: uniform white; DARKENED: uniform cream, no green, red or amber areas on snow | FAIL (first half true, tint half absent at every exposure) |
| C76 | Stars are not visible | `sky_upper_right.png`, `sky_wires.png` | Only soft elongated flakes; no fixed sharp points | LIFTED: grain and flakes only | PASS |
| C77 | Shadow areas hold faint shape, no large pure-black areas | `dark_facade_left.png`, measure | pct_near_black 0.00; darkest tile p1 0.053; left facade p1 0.084 with panel lines visible | LIFTED: full panel grid | PASS |
| C78 | Crane and tower have lower contrast than the tram and the corner building | measure, measure_pairs | crane 0.054, tower 0.129 (lit pod included) against tram_body 0.204 and corner_bldg 0.156 | n/a | PASS |

Counts: 78 claims, 56 PASS, 17 FAIL, 5 UNREADABLE.

Anti-leniency pass: all 56 PASS items were re-opened. Two were downgraded to FAIL (C16 tram likeness, C65 tram contact). C21, C37 and C43 (pantograph, bare trees, crane) are low contrast but were kept because each can be pointed at at normal size. Every FAIL was read at NORMAL, LIFTED and DARKENED. Details in `audit.md` section E.

## 3. Physical plausibility (independent of any claim)

Summary table; per-source detail follows.

| Check | Where | Seen | Verdict |
|---|---|---|---|
| Light lands on surfaces (per source) | 12 visible sources, see below | 8 sources glow and light nothing near them (three street-lamp groups, tram windows, tram headlights, far car headlights, tower/brick lit windows, tower pod); shop windows and the lower green signal do light their surroundings; upper green signal and far red signals only when lifted. Ground under the near lamp 0.512 vs 0.620 between lamps | FAIL (2 PASS, 2 UNREADABLE, 8 FAIL) |
| Shadows and contact | tram base x 0.35-0.835, y 0.875-0.91; pole bases x 0.115 and 0.92 | Nothing floats. But no object casts any shadow on the bright snow with nine lamps in view, and the tram sits on a dark plinth-like slab instead of wheels | FAIL (cast shadows); PASS (not floating) |
| Gravity and accumulation | tram roof, brick roof edges, curb, pantograph | Snow on the ground and curbs, none on walls. Tram roof boxes grey and roof edges bare while the air is full of snow; a raised pantograph touches no wire | FAIL |
| Perspective | curb, rails, lamp column, building verticals | All converge near x 0.21, y 0.81; verticals converge upward consistently | PASS |
| Scale | doors, passengers, far cars; tower | Street objects agree. Tower heights match the reference within 0.02, but its girth does not: pod 1.33x and shaft 1.45x too wide for its height, pod flatter (0.060 vs 0.093 of height) | FAIL (tower width) |
| Atmosphere and depth | far street, tower, crane vs tram | near_over_far_contrast 2.14 (reference 2.69); haze thicker with distance | PASS |
| Reflections | wet patch x 0.33-0.62, y 0.86-1.0; under headlights | Tram body and lamp column reflect below their sources. Tram headlights and far car headlights have no reflection. Signal reflections are speckle visible only when lifted | FAIL (headlights); UNREADABLE (signals) |
| Motion | whole frame | One frame only; `motion.py` not run | UNREADABLE (needs 4 frames at known dt, plus frames at t and t + 6 s) |

### 1. Light lands on surfaces, per visible source

| Source | Where | Seen | Verdict |
|---|---|---|---|
| Near street lamp, head at x 0.21, y 0.52 | road and sidewalk below it (under_lamp1, sidewalk_under_lamp1) vs between_lamps; `tile_r2c0.png` | 0.512 and 0.473 under the lamp, 0.620 between lamps; snow evenly bright, no pool, no pole shadow | FAIL (glows, lights nothing below it) |
| Lamp at x 0.48, y 0.57 | brick wall beside it, tram roof below it; `lamp2.png` | Wall next to the head is as dark as the wall far from it; only lens bloom. Ground hidden by the tram | FAIL |
| Receding lamp column x 0.19-0.21, y 0.64-0.78 | snow strip along the street; `street_lamps.png` | Haze glows around the heads; the ground strip is even | FAIL |
| Shop windows, x 0-0.11, y 0.70-0.87 | sidewalk in front; `shop_sidewalk.png` | Warm band on the sidewalk, survives DARKENED; blue_over_red 0.85 | PASS |
| Upper green signal x 0.253, y 0.47 | arm, air, road below; `signal.png`, `signal_road.png` | Green halo in the air; faint green speckle on the road only when lifted | UNREADABLE (weak) |
| Lower green signal x 0.095, y 0.685 | shop fascia and pole; `shop_windows.png` | Teal cast on fascia and pole | PASS |
| Tram windows | snow and road beside the tram; `road_under_tram.png` | No band following the windows; 1.19x against a box with less snow, 0.77x against snow far right | FAIL |
| Tram headlights x 0.795 / 0.823, y 0.817 | road ahead, air; `headlight_road.png` | Ground ahead darker than surroundings (0.376 vs 0.697); no beam | FAIL |
| Far car headlights x 0.215-0.222, y 0.815 | road toward camera; `far_cars.png` | No pool, no streak under them | FAIL |
| Lit windows of right tower and brick blocks | balcony slabs, sills, ground; `right_tower.png`, `low_brick.png` | No spill on neighbouring surfaces; ground in front of the large right-hand windows is the same cream as elsewhere | FAIL |
| Tower pod | shaft under it; `pod.png` | Underside ring bright, shaft right below it dark | FAIL (minor, far away) |
| Far red signals | road; `far_cars.png` | Red speckle only when lifted | UNREADABLE |

Summary of line 1: 2 PASS, 2 UNREADABLE, 8 FAIL. The ground reads as lit by one even fill, independent of the lamps.

### 2. Shadows and contact
- Tram, x 0.35-0.835, y 0.875-0.91 (`view_tram_under.png`): sits on a dark slab; grounded, but the slab reads as a plinth, not as a shadow or running gear. PASS for contact, with that note.
- Poles at x 0.115 and x 0.92 (`pole_base_left.png`, `pole_base_right.png`): touch the ground with no gap, no contact darkening and no cast shadow. PASS for not floating; FAIL for cast shadows: no object in the frame (poles, tram, curb-side figures, signal arm) throws any shadow on the bright snow although nine lamps are visible.
- Curb/sidewalk junction (`lowerleft_curb.png`): the curb face is shaded darker than its top. PASS.

### 3. Gravity and accumulation
- Ground snow, curb ridges: present, lower third of frame. PASS.
- Heavy snowfall in the air but the tram roof boxes are grey and the brick roof edges carry no white (`view_tram_roof2.png`), while the pantograph bar has a cap. FAIL (inconsistent accumulation).
- Overhead wires: none exist, so nothing sags or floats; but a raised pantograph touches nothing (`view_tram_roof.png`). FAIL (a pantograph up with no contact wire).
- Snow on vertical walls: none. PASS.

### 4. Perspective and geometry
Curb, rail lines, lamp column and building bases converge near x 0.21, y 0.81; verticals converge upward on both sides consistently; the tram shows side and front as its angle allows (`far_cars.png`, whole frame). PASS.

### 5. Scale
- Tram door height about 165 px, passengers' heads at about two thirds of that, far cars and storeys shrink consistently along the street. PASS.
- Famous object (tower): heights match the reference within 0.02, but girth does not: pod width 0.133 of height against 0.100 in the reference (1.33x), shaft under the pod 0.051 against 0.035 (1.45x), pod thickness 0.060 against 0.093 (a flatter, wider saucer). FAIL on real proportions in width; the silhouette is stockier than the reference (`view_towerF_top.png` vs `view_towerR_top.png`).
- Tram: three body modules where the reference vehicle has five. Recorded, part of C16.

### 6. Atmosphere and depth
near_over_far_contrast 2.14 (reference 2.69); far street contrast 0.110 against 0.204 on the tram; far blocks, tower shaft and crane drift to grey-mauve; fog thicker at the street end than in the foreground (`far_street.png`). PASS.

### 7. Reflections
- Tram body in the wet patch below it (`road_under_tram.png`): present, below the source. PASS.
- Lamp column: pale streak at x 0.193 below it. PASS.
- Tram headlights and far car headlights: strong sources close to the ground with no reflection or lit patch under them. FAIL.
- Green and red signals: only speckle, visible when lifted. UNREADABLE.
- The reflections that exist are made of isolated bright dots (sampling noise) rather than smooth streaks (`signal_road.png`, `far_cars.png`). Recorded under D.3.

### 8. Motion
One frame. Fall speed, sway, parallax between flake layers, light flicker, loop seam, tram standing still: all UNREADABLE. motion.py not run for lack of frames (see A).

## 4. Realism causes

| # | Cause | Mark | Where and what |
|---|---|---|---|
| 1 | Light | present | Lamps at (0.21,0.52), (0.48,0.57) and the receding column glow but leave no pool on the snow (under 0.512 vs between 0.620); tram windows and headlights light nothing (0.376 ahead of the nose vs 0.697 further right); no cast shadows anywhere on the snow; snow has one tint everywhere (blue_over_red 0.93-0.98) |
| 2 | Materials | severe | Tram x 0.345-0.835: flat red and flat grey-white with no gloss, panel lines or dirt, passengers are smooth pill shapes, windscreen a milky grey card; shop window x 0-0.07, y 0.72-0.87 is a flat beige gradient with a wavy silhouette; right tower panels all one blue-grey; lit windows are flat blocks of 2-4 tones. The frame reads as an untextured model in the first second |
| 3 | Micro detail and edges | present | Snow patches on the road have hard stair-stepped edges (x 0.2-0.75, y 0.88-1.0); reflections on the wet road are isolated speckle dots (x 0.19 and 0.24, y 0.83-0.96); every building edge is knife-sharp; brick texture exists on the corner and low brick buildings |
| 4 | Scale and proportion | present | Tower pod 1.33x and shaft 1.45x too wide for its height compared with the reference; tram has 3 modules against 5 and sits on a dark slab instead of bogies |
| 5 | Camera | clear | Street-level view with a near curb in the foreground, upward tilt, near flakes blurred, bloom and star rays on lamps, grain visible when lifted; not the flat-depth trap |
| 6 | Atmosphere and depth | clear | near_over_far_contrast 2.14; haze grows with distance down the street and over tower and crane |
| 7 | Color and tone | clear | pct_clipped 0.02, pct_near_black 0.00, colorfulness 0.103 (reference 0.128); cream lamps, amber shop, green signal and red lights stay separate. The frame is brighter than the reference (mean 0.327 vs 0.262, road_bottom 0.457 vs 0.329) |
| 8 | Motion and physics | not cleared (cannot be `clear` from one frame; neither `present` nor `severe` can be shown without frames) | Whole frame: needs 4 frames at known dt and a pair 6 s apart |

Fix order per the skill for what is marked: 8 (cannot be judged, frames first), 1 light, 4 scale, 2 materials (the only `severe`), 3 micro detail.

## 5. Error types (claims vs audit)

Only now were the audit verdicts compared with the sources of the claims. The 56 PASS items are `ok` and not listed.

| ID | Source | Verdict | Error type |
|---|---|---|---|
| C8 | brief | FAIL | execution error |
| C10 | brief | UNREADABLE | execution error, not readable (brief only; red speckle shows only when lifted, and the near signal is green so it throws no red at all) |
| C16 | brief | FAIL | execution error |
| C22 | brief | FAIL | execution error |
| C23 | brief+report | FAIL | false claim (the report lists overhead wires; none exist at any exposure) |
| C24 | brief | FAIL | execution error |
| C25 | brief | FAIL | execution error |
| C30 | brief | FAIL | execution error (the brief asks for red; the report itself says green, so the maker knew and did not flag it as a deviation) |
| C47 | report | FAIL | false claim (the report says "in the centre"; the tower is at x 0.39, which is where the brief wants it, so the image is right and the report is wrong) |
| C53 | brief | FAIL | execution error |
| C54 | brief | UNREADABLE | execution error: frames not delivered (brief asks for 4 frames, 1 was handed over) |
| C55 | brief | UNREADABLE | execution error: frames not delivered |
| C56 | brief | UNREADABLE | execution error: frames not delivered |
| C58 | derived | FAIL | missing consequence |
| C59 | derived | FAIL | missing consequence |
| C61 | derived | FAIL | missing consequence |
| C62 | derived | FAIL | missing consequence |
| C63 | derived | UNREADABLE | missing consequence, not readable (tint present, road reflection only when lifted) |
| C65 | derived | FAIL | missing consequence |
| C70 | derived | FAIL | missing consequence |
| C73 | derived | FAIL | missing consequence |
| C75 | derived | FAIL | missing consequence |

False claims: 2 (C23 material, C47 harmless to the image). Not readable (report-sourced): 0. Execution errors: 7 FAIL (C8, C16, C22, C24, C25, C30, C53) plus 4 unreadable brief items (C10; C54-C56 for lack of frames). Prompt errors: 0. Missing consequences: 8 FAIL (C58, C59, C61, C62, C65, C70, C73, C75) plus 1 unreadable (C63).

How far the maker's report can be trusted: of its 13 items, 11 hold in the pixels. Item 8 (overhead trolley wires) is false: there is no wire anywhere in the frame at any exposure. Item 2 misplaces the tower ("centre"; it is left of centre, as the brief wants). Item 5 truthfully says the signal is green, which contradicts the brief's red, and the report does not flag it as a deviation. The report is silent on the things that are missing (tyre tracks, wire snow, pantograph contact, roof snow) and says "a still" where four frames were due.

Unrequested, and it hurts: the dark slab under the tram that reads as a plinth (x 0.35-0.835, y 0.875-0.91). Also noted: the frame is brighter than the reference (mean 0.327 vs 0.262; road 0.457 vs 0.329).

## 6. Fixes, in order of impact

Each target is the proof check for the next round. Hints are suggestions only; the judge has not seen the code.

1. **Symptom:** the sky across the whole upper frame holds only snowflakes, tower and crane; no overhead wire, hanger or junction exists at NORMAL, LIFTED or DARKENED (C23, C24, C25), and the pantograph head at x 0.43-0.47, y 0.60 ends in empty air (C22). The reference has at least six wires crossing the upper frame. **Target:** at least five or six thin dark lines cross the upper half diagonally, visible at normal size against the sky; at least two crossing junctions with hangers; a thin white line on top of each wire, visibly lighter than the wire; one wire passes through the pantograph head bar with no gap. *Hint:* capsule or line-segment SDFs with a slight sag, drawn before the snow; snow as a thin offset strip on the up side.

2. **Symptom:** the traffic signal on the left pole arm (x 0.253, y 0.41-0.48) and the lower signal (x 0.095, y 0.685) show green; the tram is supposed to be stopped at a red light (C30), and there is no readable red glow on the road (C10). **Target:** top lens lit red on both heads, lower lenses dark; a red halo in the snowy air around each; a red streak on the wet road vertically below the arm signal (x 0.24-0.27, y 0.86-1.0) that is visible at normal exposure without lifting and is redder than the road beside it.

3. **Symptom:** lamps and lit objects glow but light nothing. Ground under the near lamp (x 0.21) is 0.512 against 0.620 between lamps (C58); the road ahead of the tram headlights is 0.376 against 0.697 for snow further right, with no beam and no reflection (C61, C62); no band of light beside the tram's lit windows (C59); no pool or streak under the far car headlights (C73); snow has one tint everywhere, blue/red 0.93-0.98 (C75); no object casts a shadow on the snow. **Target:** a pool under each near street lamp at least 1.5x the luminance of the same ground between lamps, fading with distance from the pole; a lit patch on the road in front of the tram nose at least 1.5x its surroundings, plus a bright streak below each headlight on wet ground; a brighter band on the snow along the tram's window side that fades within a few metres; a pale streak on the road below the far headlights; snow next to the shop visibly warmer, snow below the signal tinted in the signal's colour, snow beside the tram tinted warm/red (the reference reads blue/red 0.42 there); the left pole and the tram each throw a visible soft shadow away from the nearest lamp. *Hint:* every emissive needs a point or spot light term with inverse-square falloff on nearby surfaces, plus `softShadow` from the nearest lamps; the ground currently behaves as if lit by one even fill.

4. **Symptom:** materials read as an untextured model in the first second (realism cause 2, severe): the tram is flat red and flat grey-white with no gloss, panel lines or dirt; passengers are smooth pill shapes; the shop window (x 0-0.07, y 0.72-0.87) is a flat beige gradient; the right tower's panels are one blue-grey; lit windows are blocks of 2-4 tones. **Target:** the tram body shows a specular highlight or reflection of the nearby lamps and visible panel seams and door outlines; glass on the right tower reflects sky and lights differently from panel to panel; lit windows show interior variation (mullions, blinds, differing tone) rather than flat blocks; brightness of the tram body should drop toward the reference (tram_body 0.506 now, 0.321 in the reference). *Hint:* `shadePBR` with `fresnelSchlick`, roughness driven by `fbm`, per-cell `hash` variation for windows, `opEngrave` for seams.

5. **Symptom:** the tram does not read as the reference vehicle (C16) and does not stand on wheels (C65): the windscreen is a mid-grey milky pane, not dark glass; the white band sits at window level instead of below a dark window band; a dark slab with its own front face sticks out under the body (x 0.35-0.835, y 0.875-0.91) and the red skirt stops 20-30 px above the road. **Target:** a dark windscreen that stays dark in the DARKENED view with only the cab interior faintly visible; a dark window band with the white band below it as in the reference; no slab; the skirt reaches down to just above the rails, with wheels or bogie covers visible at the rail line and a soft shadow, not a box, under the body. Three body sections stay, as the brief says.

6. **Symptom:** snow is falling everywhere but the tram's roof boxes are mid-grey and the brick buildings' roof edges are bare (C53). **Target:** a white layer on the tram roof and roof equipment, and a thin white line along the roof edges and parapets of the brick buildings and on window sills, as bright as the curb snow in the DARKENED view; still none on vertical walls.

7. **Symptom:** the road has no tyre tracks (C8); the only linear marks are four rail-thin lines. The white patches have hard stair-stepped edges and read as clean snow, not slush. **Target:** at least one pair of wider (roughly car-tyre width), soft-edged, darker wet lanes running through the slush toward the vanishing point, clearly distinct from the rails; patch edges irregular and soft, with greyer slush near the lanes and cleaner snow at the curbs.

8. **Symptom:** the tower is stockier than the real one: main pod width 0.133 of the tower height against 0.100 in the reference, shaft under the pod 0.051 against 0.035, pod thickness 0.060 against 0.093. Heights are right (pod centre 0.658, SkyPod 0.83, antenna start 0.84, same as the reference by the same method). **Target:** pod width about 0.10 of the visible tower height, shaft below the pod about 0.035, pod thickness about 0.09; heights unchanged.

9. **Symptom:** flakes are equally near-white everywhere; those inside the lamp halos are no brighter than those against the dark sky (C70). **Target:** flakes within the halo of each street lamp clearly brighter than flakes against the unlit sky and dark facades, which become faint specks. *Hint:* keep a low base visibility and multiply by local light near lamps.

10. **Symptom:** the reflections that exist on the wet road (x 0.19 and 0.24, y 0.83-0.96) are isolated bright dots; the green and red signal reflections read only when lifted (C63, C10). **Target:** continuous vertical streaks below each source, darker than the source, visible at normal exposure. *Hint:* this looks like under-sampled glossy reflection; a filtered or analytic streak avoids the speckle.

11. **Symptom:** motion cannot be judged at all: one frame was supplied instead of four (C54, C55, C56; plausibility line 8; realism cause 8). **Target:** deliver the four frames the brief names (iTime 2.0, +1/30, +2/30, +3/30) and, to prove the loop, one frame at iTime 8.0 that is pixel-identical to the frame at 2.0 apart from noise. The next judge round will run `motion.py --dt 0.0333` and expect: flakes travelling downward in every part of the frame, near flakes moving more pixels per frame than far ones, a fall speed consistent with 0.5-1.5 m/s at the scene scale, no brightness flicker, and a static tram.

The next maker report must say, for each target above, where in the frame it can be seen.

## 7. Version comparison

Not applicable: one version was judged.

## 8. Taste notes (not part of the audit)

- The layout is close to the reference and the depth works; that part should be kept untouched in the next round.
- The large blurred foreground flakes are a good cue, but several of them are big enough to compete with the tower; the reference keeps them smaller.
- Overall exposure is higher than the reference, which costs some of the night mood.

## 9. Measurements

`measure.py` (images resized to 960 px wide by the script), frame / reference:

| Metric | frame.png | reference.png |
|---|---|---|
| tone mean / median | 0.327 / 0.273 | 0.262 / 0.235 |
| p5 / p95 | 0.124 / 0.726 | 0.084 / 0.540 |
| dynamic_range | 0.753 | 0.704 |
| pct_near_black / pct_clipped | 0.00 / 0.02 | 0.01 / 0.09 |
| laplacian_var_x1e4 / pct_flat_tiles | 43.37 / 13.4 | 37.82 / 18.0 |
| near_over_far_contrast | 2.14 | 2.69 |
| blue_over_red near / far | 0.88 / 1.45 | 0.76 / 1.73 |
| colorfulness | 0.103 | 0.128 |

Region means in the frame that carry findings: under near lamp 0.512, between lamps 0.620; road beside tram 0.536, road far from tram 0.450, snow far right 0.697; road ahead of headlights 0.376; tram body 0.506 (reference 0.321); road bottom strip 0.457 (reference 0.329). Snow blue/red: by shop 0.93, under signal 0.94, beside tram 0.95, far right 0.98 (reference 0.78, 0.87, 0.42, 0.90).

Tower (pillow ruler crops; base hidden behind buildings in both images and estimated from the horizon row, uncertainty about 0.01-0.02): frame pod 0.629-0.689, SkyPod 0.828, antenna start 0.840; reference pod 0.613-0.706, SkyPod 0.831, antenna start 0.841. Axis x: frame 0.39, reference 0.38.

`exposures.py`: 3x3 grid plus 34 regions, 43 sheets in `evidence/`, all opened. `motion.py`: not run (one frame). Raw output: `evidence/measure.txt`, `evidence/measure_pairs.txt`, `evidence/exposures_grid.txt`, `evidence/exposures_roi.txt`.

## Verdict

REWORK. The camera, layout and depth match the reference and should be kept, but a whole layer of the brief is absent and was reported as present (overhead wires, C22-C25), the signal is green where the scene's premise is a red light (C30), 8 of 12 light sources light nothing around them, materials are severe, and the real-time looping snowfall cannot be judged at all because three of the four required frames were not delivered.
