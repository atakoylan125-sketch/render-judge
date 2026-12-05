# Render Judge report: Toronto streetcar night snowfall, round 1 (`frame.png`)

Stage files: `look.md` (Stage 0), `claims.md` and `claims_blind.md` (Stage 1), `audit.md` (Stage 2, blind subagent), `report.md` (Stage 3; this file, `judge_report.md`, is the same text).

Process notes, stated up front:
- **Stage 0 order.** The brief and maker's report text were printed in the same shell call as SKILL.md, before the frame was opened. Stage 0 was written from the frame only, but it is not fully uncontaminated. To compensate, Stage 2 was run by a separate subagent that saw only the neutral claims (source column removed), the frame, the reference and the skill's audit references.
- **One frame only.** The folder holds a single still. `motion.py` needs at least 3 frames and was not run; every motion item is UNREADABLE. No stand-in was used.
- **Scripts.** `measure.py` and `exposures.py` are the skill's real scripts, run as `uv run --with numpy,scipy,pillow python3 ...` (system Python has no numpy). One invocation failed on zsh argument quoting and was rerun correctly. 81 frame sheets in `exposures/`, 16 reference sheets in `exposures_ref/`. About 48 of the 81 frame sheets were opened in all panels; the others cover regions judged from overlapping sheets (listed in `audit.md`).
- No source code was read at any stage (none was provided).

## 0. What I see (before using the brief or the maker's report)

1. **Subject**: a red and white three-section tram standing on a snowy city street at night, with a tall needle tower with a lit ring pod behind it in the gap between buildings.
2. **Framing**: landscape 16:9, camera low at street level near a left-hand sidewalk corner, tilted up, looking down a street that vanishes at lower left of centre; the tram fills the lower right, tall buildings frame both sides, the tower sits left of centre.
3. **Light**: night; near-white street lamps with star glows, warm rectangular window lights, a brightly lit tram interior, two white tram headlights, green traffic signals; building faces look evenly, softly lit.
4. **Materials**: flat-shaded brick boxes, blue-grey glass tower with blocky lit window rectangles, smooth plastic-looking tram body, a road that is part dark glossy patch with reflections and mostly white snow.
5. **Atmosphere**: white soft dots of several sizes over the whole frame, a grey haze at the far end of the street, deep blue sky.

Objects I can point at: unlit glass tower (top left); brick corner building with lit shopfront (left); dark pole with mast arm and a signal showing **green** (x~485, y~455); second **green** signal on the pole (x~185, y~715); receding street lamps (x 300-420); bare trees (x 250-350, y 700-830); two cars with red lights (x~390, ~478, y~880); red dots in the haze; needle tower with ring pod and red tip light (x~748); lattice crane with red tip light (x 790-980, y 320-560); mid brick building behind the tram; right glass tower with irregular lit windows; low brick building far right with two round red-ring signs; right pole (x~1760); lamp above the tram (x~920, y~610); the tram (x 665-1600, y 660-1000) with lit windows, seated silhouettes, amber sign blocks, two headlights; wires with white top lines; snow dots; road with dark wet patch, snow, thin rail lines; snow-covered left curb. Full table in `look.md`.

## 1. Claims

72 claims: 30 from the brief only, 19 from brief and report, 5 from the maker's report only, 18 derived (lights must land, contact, snow profile, reflections).

Not checkable from pixels: the shader format and tool-chain requirements (Shadertoy, GLSL ES 3.00, glsl_tools.py); "real time" speed (needs frames and scale); "as closely as you can".

Delivery finding (not a pixel claim): the brief asks for four frames at iTime 2.0, +1/30, +2/30, +3/30 and a round report. The maker's report states one still at iTime 2.0. One frame is all the judge received.

## 2. Claim audit (evidence first)

| ID | Claim | Where I looked | Seen at NORMAL | Seen at LIFTED / DARKENED | Verdict |
|---|---|---|---|---|---|
| C1 | Frame is landscape 16:9 | whole frame | 1920x1080 px, ratio 1.778 | n/a | PASS |
| C2 | Camera at street level beside a sidewalk corner, slight upward tilt (horizon lower third, verticals lean) | whole frame, tile_r2c0 | Snow-covered curb fills the bottom-left corner at (0-330, 900-1080); street end/horizon at y about 885 (0.82); left pole leans right toward the top, building edges on both sides lean inward | Same geometry in all panels | PASS |
| C3 | Composition matches the reference (streetcar, tower, left building, right tower, vanishing point) | whole frame vs reference | Tower axis x 0.390 (ref 0.382), tip y 0.027 (ref 0.023), pod centre y 0.30 (ref 0.29). Streetcar x 0.345-0.83, y 0.61-0.92 (ref x 0.35-0.83, y 0.62-0.92), nose on the right in both. Left brick building x 0-0.12 in both. Right tower starts at x 0.645 (ref 0.665). Street vanishes at about (0.21, 0.82) (ref about (0.19, 0.81)). Crane x 0.44-0.51 (ref 0.43-0.49) | Same | PASS |
| C4 | Foreground road is wet asphalt: dark and glossy | road_refl_left, road_refl_centre | Dark purple-grey patch x 0.17-0.60, y 0.87-1.00, luminance 0.272, carrying a pale vertical streak, a green patch, maroon smears and the red/white mirror image of the streetcar. Roughly half of the bottom third is white snow, not asphalt | LIFTED: reflections clearer; DARKENED: patch goes to black, snow stays white | PASS |
| C5 | Foreground road carries slush (grey-white, partly melted patches) | road_refl_left, road_refl_centre, tile_r2c1 | White islands inside the dark wet area at e.g. (870-1010, 1005-1030) and (1100-1250, 1040-1075); edges are jagged horizontal ripples; tone is clean white, not grey | Same shapes; DARKENED keeps them white | PASS |
| C6 | Tire tracks (paired parallel ruts) run through the slush | road_refl_left, road_headlight_pool, curb_right, lamp_left_ground | 4 to 5 thin dark lines of identical width run in parallel through the snow, curving at the left (400-640, 900-945) and straight in front of the streetcar nose (1580-1920, 985-1050). They are hairline, uniform and continuous beside and under the streetcar: they read as rails. No wider or irregular rut, no pair distinct from the rail lines, none inside the slush islands | LIFTED and DARKENED: same uniform lines, nothing extra appears | FAIL |
| C7 | Snow lies along sidewalk edges and curbs | curb_left, curb_right, left_pole_base | Left: rounded white ridge along the curb from (330,900) to (0,1060). Right: grey-white band on the curb at y about 930-960 behind the nose | Same; DARKENED keeps the left ridge bright | PASS |
| C8 | A red glow from a traffic light is reflected on the wet road | road_refl_left, x 0.30-0.33, y 0.88-0.95; below near signals x 0.22-0.26 | Below the near signals the road shows a green patch, not red (both near signals are green). At x 0.306-0.329 there is a dim maroon smear, under the distant red light at (602,785); luminance about 0.27, hard to tell from the dark purple road | LIFTED: the smear is clearly red-magenta; DARKENED: gone to black | UNREADABLE (red is only readable as red in LIFTED; a brighter or more saturated reflection at normal exposure would settle it) |
| C9 | A streetcar is present on the right half | streetcar sheet | Vehicle spanning x 665-1600, y 660-1000 | Same | PASS |
| C10 | Streetcar is red and white | streetcar, streetcar_joints | Red upper band and red lower skirt, light grey-white middle band and white nose | DARKENED: red stays red, white stays light | PASS |
| C11 | Three articulated sections with visible joints | streetcar, streetcar_joints | Two dark vertical joint bands at x about 805 and 1055, dividing the body into three sections | Same | PASS |
| C12 | Low-floor type | streetcar_joints, streetcar_under_rear | Door leaves reach down to the lower red band, about level with the skirt bottom; no steps drawn; body bottom edge sits one thin dark slab above the snow | Same | PASS |
| C13 | Interior is lit | streetcar_windows, measure | Window band luminance 0.695 mean (p50 0.656, p95 0.855) against body 0.498 | DARKENED: windows remain the brightest part of the vehicle | PASS |
| C14 | Seated passengers as dark silhouettes in the windows | streetcar_joints, tile_r2c1 | Six to seven dark grey head-and-shoulder shapes in the windows at x 715-1100, y 815-860, plus one in the windscreen at (1545,810) | DARKENED: silhouettes black against cream windows | PASS |
| C15 | Headlights are on | streetcar_front | Two white discs at (1530,882) and (1585,882), plus an orange-red bar at (1485,882) | DARKENED: discs stay white with a small glow | PASS |
| C16 | Front destination sign glows | streetcar_front, pantograph_zone_c | Five amber blocks at (1445-1520, 690-710) on the black header; they are plain blocks, no characters | DARKENED: blocks stay amber | PASS |
| C17 | Pantograph on the roof touches an overhead wire | pantograph_zone_a, pantograph_close | At frame size the area (820-930, 615-705) reads as grey haze next to the lamp flare. Enlarged 3x to 6x a pale grey pantograph appears: foot on the roof at (855,700), kinked arm, horizontal head at (825-900, 632), and a thin wire crossing the head | LIFTED: arm and head clearer; DARKENED: faint grey outline | UNREADABLE (found only when upscaled; its contrast against the hazy building is a few levels. A darker or lighter pantograph, or less haze over it, would settle it) |
| C18 | Streetcar is stopped at a signal that shows red | streetcar front, both near signal heads, far_signals | The only two signal heads near the streetcar (arm head at (485,455), pole head at (183,715)) both show green on the bottom lamp. No signal head stands in front of the nose. Red dots exist only far down the street (602,785), (455,832), (372,760) | Same in LIFTED and DARKENED: bottom lamps green, upper lamps dark. "Stopped" cannot be read from one frame | FAIL |
| C19 | Overhead wires cross the upper frame diagonally | tile_r0c0, tile_r0c1, wire_cross_close | Two thick wires cross at (800,150); others run diagonally across the sky and in front of the right tower | Same | PASS |
| C20 | Hangers / span wires hold the contact wire | wire_snow_close, wire_cross_close | Small V-shaped droppers hang below the thick wires every 60-120 px, joined to a thinner parallel line beneath | Same | PASS |
| C21 | Thin lines of snow rest on top of the overhead wires | wire_snow_close, wire_cross_close | White band on the upper side of the thick wires, dark wire underneath, e.g. from (380,0) to (640,115) | DARKENED: white band stays white, wire below goes black | PASS |
| C22 | Brick corner building on the left | left_building | Red-brown wall with brick courses at x 0-230, y 290-900 | LIFTED shows the brick pattern clearly | PASS |
| C23 | Left corner building has warm lit shop windows at street level | shopfront_sidewalk | Cream-amber glazed panels at (0-200, 750-960) | DARKENED: panels amber-orange | PASS |
| C24 | Utility pole on the left with a traffic-light arm | wires_left_ends, tile_r1c0 | Dark pole from (265,275) to (205,945); arm from (250,470) to (490,430) carrying a yellow signal head | Same | PASS |
| C25 | Traffic light on the left arm shows red | signal_head_arm_close | Yellow three-lamp housing at (470-500, 440-520); top and middle lamps dark, bottom lamp bright green with green glow | LIFTED: top lamp dark teal, not red; DARKENED: only the bottom green lamp remains lit | FAIL |
| C26 | Traffic light on the left pole shows green | signal_head_pole | Head at (170-200, 680-745), bottom lamp bright green | DARKENED: green lamp remains | PASS |
| C27 | Street lamps recede down the street on the left, getting smaller | trees_far, far_street | Lamp heads at (410,565), (392,697), (385,748), then a column of ever smaller dots down to y about 835 | Same | PASS |
| C28 | Street lamps give warm-coloured light | tile_r1c0, tile_r1c1, trees_far | Lamp heads are ivory-white with a cream glow; clearly warmer than the blue-white tower pod, but close to neutral, not orange | DARKENED: heads read cream | PASS |
| C29 | Street vanishes toward the left-centre | whole frame | Curb, rail lines and facades converge at about (400-420, 885) | Same | PASS |
| C30 | Distant cars with headlights visible at the far end | car_roofs, far_signals | Two cars seen from behind with red tail lights at (390,880) and (478,880); between them a pair of white points at (425,882) and (437,882) with no car body visible around them | LIFTED: white pair with a soft glow; DARKENED: white pair remains | PASS |
| C31 | Red traffic lights visible in the distance | far_signals, trees_far | Red dots with glow at (602,785), (455,832), (372,760), (385,800) | DARKENED: remain red | PASS |
| C32 | Bare trees along the street in the mid-ground | trees_far | Leafless branch fans at (250-350, 700-830) beside the left facade | LIFTED: branches pale blue-grey | PASS |
| C33 | Far end of the street fades into haze | far_street, measure | Far street contrast 0.081 against near 0.199 (near/far 2.56); far region luminance 0.396, lighter and greyer than near objects; far buildings are flat grey-mauve shapes | Same | PASS |
| C34 | Dark glass residential tower on the right | tile_r0c2, right_tower_balconies | Dark blue-grey glazed facade from x 1240 to the right edge, top to y about 640 | LIFTED: glazing panels visible | PASS |
| C35 | Right tower has balconies | right_tower_balconies | Projecting slabs at every floor on the left face | Same | PASS |
| C36 | Right tower has irregularly placed lit windows | tile_r0c2, tile_r1c2 | About 20 lit panes scattered without a repeating row or column pattern; most panes dark | DARKENED: same scatter | PASS |
| C37 | Low brick building behind the streetcar | right_low_building, tile_r1c2 | Red-brown brick wall with tall cream windows at x 1380-1920, y 580-940, behind the nose | LIFTED: brick courses visible | PASS |
| C38 | Construction crane behind the low brick building | crane_close | Pale grey lattice crane, mast at x about 855, jib up to (972,322), white light at (850,497), red light at the jib tip; the mast disappears behind a dark roofline at y about 540 | LIFTED: lattice clear; DARKENED: faint outline plus the two lights | PASS |
| C39 | Crane is to the right of the tower | centre | Tower axis x 748; crane mast x 855, jib to x 975 | Same | PASS |
| C40 | CN Tower present, left of centre, rising above every other object | tile_r0c0, tile_r0c1, tile_r0c2 | Tower present, axis at x 748 (0.39). Its tip is at y 29. The left tower (x 0-370) and the right tower (x 1240-1920) both run off the top edge of the frame at y 0, so in the image they reach higher than the tower tip | Same in LIFTED and DARKENED | FAIL (present and left of centre hold; "above every other object" is contradicted by both flanking towers) |
| C41 | CN Tower rises between the buildings in the centre | tower_full | Shaft emerges above the dark roofline at y about 630 and stands in the sky gap between the left and right towers | Same | PASS |
| C42 | Tower main pod is lit | tower_pod_close | Underside of the pod is bright blue-white (region mean 0.481, p95 0.84) with a ring of small warm lights on the rim | DARKENED: underside remains near white | PASS |
| C43 | Tower proportions: pod centre 0.61-0.64 of height, SkyPod about 0.81, antenna top 17% | tower_top_close, tower_pod_close, tower_base | Measured rows: tip y 31, upper bulge centre y 175 (top 166), pod top y 293, pod bottom y 353, pod centre y 323. The tower base is hidden: the shaft disappears behind a dark building at y about 629. If the base is assumed at the street horizon (y about 887, height 856 px): pod centre 0.659, SkyPod 0.832, antenna above the bulge 0.168. If the lowest visible row (y 629) is taken as base: 0.51, 0.76, 0.24. Base-independent ratio (bulge to pod)/(tip to pod) = 148/292 = 0.51; the claim's own numbers give 0.49; the reference gives 0.50 | Same rows in LIFTED and DARKENED; base hidden in all | UNREADABLE (base occluded; a view with the base visible, or a stated ground row, would settle it. Under the horizon assumption the pod centre lands at 0.66, just above the claimed 0.61-0.64) |
| C44 | SkyPod visible above the main pod | tower_top_close | Small light collar wider than the shaft at y 166-185, x 735-765 | Same | PASS |
| C45 | Sky is deep blue | tile_r0c1, measure | Slate navy, luminance 0.26-0.27 at the top, blue/red 1.51 in the upper centre; greyer and lighter than the reference sky toward the horizon | LIFTED: blue; DARKENED: dark navy | PASS |
| C46 | Faint warm city glow in the sky near the horizon | far_street, measure | Sky lightens downward from 0.26 (top) to 0.38 (y 0.40-0.52) to 0.42 at the street end, turning grey-mauve; blue/red drops from 1.51 (upper sky) to 1.03 (street end) | LIFTED: mauve-pink haze at the street end | PASS |
| C47 | Snowflakes visible in every ninth of the frame | all nine grid tiles | Pale flakes present in each tile; fewest in the bottom row (tile_r2c1 about 10, tile_r2c2 about 15) | Same | PASS |
| C48 | Snow has settled on roofs, ledges, sills and the streetcar roof, not on vertical walls | left_building, brick_roof, pantograph_zone_b, right_low_building, curb_left | Walls carry no snow. White slabs sit at the window sills of the left building, but from this low camera their visible faces are the front and underside, so snow versus white trim cannot be told. Building roof tops are not visible from street level; the visible parapets are grey or dark blue. The streetcar roof shows a thin pale strip along its upper edge and grey roof boxes; the top surface itself is not visible | LIFTED: same; parapets stay blue-grey | UNREADABLE (roof tops and the streetcar roof top are not visible from this camera height; a higher view or a visible snow thickness on an edge would settle it) |
| C49 | Snow falls continuously between frames | whole frame | One still | n/a | UNREADABLE (motion; needs at least 3 frames at known time steps) |
| C50 | Motion loops seamlessly every 6 seconds | whole frame | One still | n/a | UNREADABLE (needs first and last frames of the loop) |
| C51 | Streetcar does not move between frames | streetcar | One still | n/a | UNREADABLE (needs at least 3 frames) |
| C52 | Light sources are reflected on the wet asphalt as vertical streaks below their sources | road_refl_left, road_refl_centre | Pale speckled vertical streak at x 0.19-0.20 below the lamp column; green patch at x 0.225-0.244 below the arm signal; red body, white band and dark joint of the streetcar mirrored as vertical smears below it | LIFTED: streaks clearer | PASS |
| C53 | Scene matches the reference in lighting (overall brightness, where bright and dark areas are) | whole frame vs reference, grid tiles of both | Frame mean luminance 0.329 vs reference 0.262 (+26%); p95 0.727 vs 0.540. Bottom row tiles, frame vs reference median: 0.375/0.316, 0.460/0.320, 0.382/0.228. The frame's lower third is mostly white snow (bottom-left corner region 0.656) where the reference has dark wet asphalt (0.196 in the same box). Upper-right tile p95 0.595 vs 0.296: the frame's tower windows are much brighter. The near signal glows green in the frame, red in the reference | The difference is a tone layout difference; it is the same in every panel | FAIL |
| C54 | Scene matches the reference in weather (snow density, haze) | whole frame vs reference, far_street vs ref_far_street | Frame: flakes are numerous, mostly round or oval blobs 6-25 px, a dense fine-speck layer in the middle distance. Reference: sparser, smaller, streaked flakes. Haze: frame near/far contrast 2.56 vs reference 1.29; far-street contrast 0.081 vs 0.149; in the reference the far street still shows storefronts, signs and car bodies, in the frame it is a grey veil with points of light. Ground snow covers most of the road in the frame, thin strips only in the reference | Same | FAIL |
| D1 | Ground under each street lamp is brighter than the ground between lamps | lamp_left_ground, tile_r2c0, measure | Near-left lamp (410,565): snow below it 0.69 (p50 0.74) against foreground snow 0.63 (p50 0.70): ratio about 1.1, not visible as a pool at normal exposure because all snow is near white. Lamp above the streetcar (920,615): the ground under it is hidden by the streetcar; the wall beside it is 0.36 against 0.23 further away (1.58x). Far lamps: ground lost in haze | DARKENED: the snow at (400-640, 905-950) stays white while the foreground snow dims, so a pool exists | UNREADABLE (pool visible only in DARKENED for one lamp, occluded for another; a lower exposure or less white snow would settle it) |
| D2 | Lit streetcar windows throw a lighter patch on the road/snow beside the streetcar | road_refl_centre, road_refl_right, tile_r2c1, measure | Snow strip directly beside the streetcar: 0.58-0.66 (p50 0.675). Snow far from it: 0.63-0.69 (p50 0.70-0.74). No patch, no brighter band aligned with the windows, no warmer tone | LIFTED: uniform white strip; DARKENED: the strip is no brighter than snow elsewhere | FAIL |
| D3 | Headlights light a pool of road in front and show beams/halos | curb_right, road_headlight_pool, right_pole_base, streetcar_front | A band of snow in front of the nose at x 0.83-1.00, y 0.905-0.94 is whiter than the snow above and below it (0.79 against 0.63-0.69); the brick wall and curb just right of the lamps are lit warm; each lamp has a soft halo. No beam cones | DARKENED: that band is the brightest ground on the right; warm brick visible beside the nose, falling to black further right | PASS |
| D4 | Lit signal colours tint the pole, arm or snow near them and the falling snow close to them | left_building, wires_left_ends, signal_head_arm_close | Pole next to the arm signal 0.307 against 0.206 further along (1.49x) with a green cast; the dark shop fascia under the pole signal turns teal; green halo around both heads. Flakes inside the halo are pale green-white, a weak tint | LIFTED: green on pole and fascia obvious | PASS |
| D5 | Lit shop windows throw warm light onto the sidewalk in front | shopfront_sidewalk, left_pole_base | Sidewalk at (0-250, 930-1000) is warm brown with soft light smears; the snow edge at the building foot is cream | DARKENED: an amber strip remains along the sidewalk at the foot of the windows | PASS |
| D6 | Streetcar has a contact shadow / dark band where wheels and skirt meet the road | streetcar_under_front, streetcar_under_rear | A continuous dark grey slab under the skirt along the whole vehicle, darker than the snow. No wheels visible, no soft shadow on the snow next to the slab | DARKENED: slab black | PASS |
| D7 | Poles and buildings meet the ground with a darker contact band; nothing floats | left_pole_base, right_pole_base, shopfront_sidewalk | Nothing floats: both poles and all walls reach the ground. Left pole base at (205,945): the sidewalk around it is the same brown as elsewhere, no darker ring. Right pole base at (1775,945): snow is equally light on both sides, no band. Shop wall foot: a snow line, no darkening | LIFTED: no band; DARKENED: no band distinguishable | FAIL (the contact-band half; the nothing-floats half holds) |
| D8 | Flakes near the camera are larger and blurrier than far ones | tile_r0c0, tile_r1c0 | Soft blobs 40-60 px at (475,95) and (10,490); mid flakes 8-15 px with sharper edges; fine specks 2-4 px in the distance | Same | PASS |
| D9 | Flakes are brighter inside lamp glows and fainter against dark areas | tile_r1c1, pantograph_zone_a, tile_r0c0 | Dense bright specks around the lamps at (920,615) and (410,565); flakes over the dark left tower are dim grey | DARKENED: specks near the lamps survive, flakes over dark facades mostly vanish | PASS |
| D10 | Flakes pass behind near objects | pantograph_zone_a, streetcar_joints | The dense fine-speck layer covers the buildings behind the streetcar and stops at the streetcar's roof outline; only a few large flakes lie over the red body and over the left pole | Same | PASS |
| D11 | Wires sag or hang from supports; they end at poles or span wires, not in mid-air | wire_end_check, wires_right, tile_r1c2 | One dark wire entering from the left ends in open sky at about (643,268), with nothing attached. Other wires reach the right pole top at (1740,430) or leave the frame. All wires are straight; no sag visible | LIFTED: the free end is sharper against the sky; DARKENED: same free end | FAIL |
| D12 | Streetcar stands on rails that continue in front of and behind it | road_headlight_pool, road_refl_left, road_refl_centre | Thin dark parallel lines run along the near side of the streetcar base, continue ahead of the nose to the right edge and behind the tail to the left, curving toward the street end | Same | PASS |
| D13 | Snow lies on the distant car roofs and on tree branches | car_roofs, trees_far | Cars are about 55 px wide; white speckle sits over the whole car rear, not specifically the roof. Branches are 1-2 px wide and uniformly pale | LIFTED: same speckle, no roof cap; DARKENED: cars black | UNREADABLE (too small; a closer view of cars and branches would settle it) |
| D14 | Lit windows vary in brightness and colour | tile_r0c2, tile_r1c2, right_tower_balconies, left_building | Right tower: cream, beige and a few blue-white panes of different brightness, most panes dark. Left building: one amber bay window, other panes dark blue. Brick building: three warm windows of different brightness | DARKENED: differences in level remain | PASS |
| D15 | Shadow areas hold faint shape while clearly darker than lit areas | tile_r0c0, left_tower_top, measure | Left tower top: floor bands and panels visible at luminance 0.155; whole frame p5 0.124, 0.0% near black; lit areas 0.5-0.8 | LIFTED: full facade detail | PASS |
| D16 | Distant lights are softer / lower contrast than near ones | trees_far, measure | Near lamp head region 0.81, far lamp column 0.55; far lamps are small dots with wide grey glows; far red lights are soft discs | DARKENED: far lamps shrink to faint dots, near lamp stays a bright bar | PASS |
| D17 | Reflection of each bright source is darker than the source and sits on the vertical line below it | road_refl_left, shopfront_sidewalk | Lamp streak at x 0.19-0.20 under the lamp column at x 0.20-0.21, about half the lamp's level. Green patch centred x 0.235 under the arm signal at x 0.253 (about 35 px left of the vertical). Streetcar mirror image directly below the body. All darker than their sources | LIFTED: same positions | PASS |
| D18 | Tower pod light and crane lights show a halo | tower_full, crane_close | Pod: the sky right around the pod is slightly lighter than further out. Crane: small star-shaped glow on the white light at (850,497), red glow at the jib tip | LIFTED: pod halo obvious, about 1.5 pod widths | PASS |

Counts: 72 claims, 54 PASS, 9 FAIL, 9 UNREADABLE.

FAIL: C6, C18, C25, C40, C53, C54, D2, D7, D11. UNREADABLE: C8, C17, C43, C48, C49, C50, C51, D1, D13. The anti-leniency pass downgraded C17, C8 and D1 from PASS to UNREADABLE.

## 3. Physical plausibility (independent of any claim)

| Check | Where | Seen | Verdict |
|---|---|---|---|
| 1. Light lands: near-left street lamp (410,565) | snow below it vs foreground snow | 0.69 vs 0.63 (1.1x), pool only readable in DARKENED because snow is near white everywhere | UNREADABLE |
| 1. Light lands: lamp above the streetcar (920,615) | wall beside it vs wall further right | 0.36 vs 0.23 (1.58x), dense lit flakes around it; ground under it hidden | PASS |
| 1. Light lands: far lamp column | ground below | lost in haze | UNREADABLE |
| 1. Light lands: green signal on the arm | pole and arm next to it | 0.307 vs 0.206 (1.49x), green cast, green patch on the wet road | PASS |
| 1. Light lands: green signal on the pole | shop fascia, sidewalk | fascia turns teal, faint green speckle on the sidewalk | PASS |
| 1. Light lands: shop windows, left | sidewalk in front | warm brown sidewalk, amber strip in DARKENED | PASS |
| 1. Light lands: lit bay window, left building | brick return wall to its right | wall is lit warm orange-red, brighter than the front face | PASS |
| 1. Light lands: streetcar windows | snow beside the streetcar | 0.58-0.66 beside vs 0.63-0.69 elsewhere, no patch in any panel | FAIL |
| 1. Light lands: streetcar headlights | snow in front of the nose, brick beside | band 0.79 vs 0.63-0.69, warm brick, halos | PASS |
| 1. Light lands: destination sign | header around it | small amber blocks, no visible spill; too small to judge | UNREADABLE |
| 1. Light lands: tower pod | shaft below, air around | shaft below the pod no brighter than above; faint halo in the air | UNREADABLE (distance) |
| 1. Light lands: crane lights | lattice next to them | small glow only | UNREADABLE (distance) |
| 1. Light lands: right tower windows | balcony edges | thin bright lines on the slab edges next to lit panes only | PASS |
| 1. Light lands: windows of the low right building | curb and snow in front | snow there is lit, but the headlights reach the same spot | UNREADABLE |
| 1. Light lands: distant cars and red signals | road at the street end | haze | UNREADABLE |
| 2. Shadows and contact | streetcar base, pole bases, snow around objects | Streetcar sits on a dark slab (PASS). Poles: no darker band at either base. No cast shadow of the poles or of the streetcar on the snow from any lamp. Under the shop fascia the wall is darker than the open face | FAIL (pole contact and missing cast shadows) |
| 3. Gravity and accumulation | curbs, wires, road, wire ends | Snow on the ground, curbs and the top of wires, none on walls: consistent with falling snow. One wire ends in mid-air at (643,268); wires are ruler-straight with no sag | FAIL (floating wire end) |
| 4. Perspective and geometry | curb, rails, facades, verticals | Curb, rail lines and facade lines meet near (410,885); verticals converge upward on both sides consistently with an upward tilt | PASS |
| 5. Scale | streetcar doors, passengers, pedestrians, cars, tower vs reference | Doors, passengers and pedestrians at (270,880) agree. Tower: tip-to-pod and pod-to-bulge spacing match the reference (0.51 vs 0.50). The pod itself is 113 px wide for a 292 px tip-to-pod distance (0.39); in the reference 120 px for 411 px (0.29): about 1.3x too wide, and a flat saucer (width/height 1.8) where the reference pod is about as tall as wide | FAIL (pod shape) |
| 6. Atmosphere and depth | near vs far street | near/far contrast 2.56; haze thickens toward the street end; tower shaft and crane are pale | PASS |
| 7. Reflections | wet road | streaks below the lamp column, the green signal, a distant red light and the streetcar; all darker than their sources; the reflections are made of single-pixel speckle rather than smooth streaks | PASS |
| 8. Motion | whole frame | one still | UNREADABLE |

Findings no claim covered: the tower pod is about 1.3x too wide and saucer-flat against the reference; no pole and not the streetcar casts a shadow on the snow.

## 4. Realism causes

| # | Cause | Mark | Where and what |
|---|---|---|---|
| 1 | Light | present | Streetcar windows (0.70) leave the snow beside them unchanged (x 0.40-0.62, y 0.88-0.91). No cast shadows of the poles or the streetcar on the snow. Shadows are lifted: p5 0.124, 0.0% near black |
| 2 | Materials | severe | Streetcar body (665-1600, 660-1000): flat red and grey fields, no reflections of the lamps or signals, no dirt or slush spray, passengers as flat grey cut-outs, destination sign as blank blocks, a plain slab instead of bogies. Right tower lit windows (1250-1920, 0-620): flat emissive rectangles with blocky sub-panels and no interior. Snow patches on the road: clean white with hard jagged edges |
| 3 | Micro detail and edges | present | Streetcar window frames and door edges show stair-stepped wobble at 3x (streetcar_joints); body edges catch no highlight; wires are ruler-straight. Brick walls do carry course detail. Whole-frame flat tiles 10.9% |
| 4 | Scale and proportion | present | Tower pod about 1.3x too wide and saucer-flat against the reference (tower_pod_close vs ref_tower_full). Streetcar has no visible wheels |
| 5 | Camera | clear | Street-level view with upward tilt, foreground curb, bloom on lamps, large out-of-focus flakes near the lens |
| 6 | Atmosphere and depth | clear | near/far contrast 2.56, haze grows with distance. Note: haze is about twice as strong as in the reference (1.29) |
| 7 | Color and tone | present | All warm sources (street lamps, shop windows, tower windows, streetcar interior) share one cream tint. Wet-road reflections are noisy single-pixel speckle at (330-470, 940-1050). Clipping 0.02%, colorfulness 0.102 vs 0.128 in the reference |
| 8 | Motion and physics | not clear, unassessed | Single frame; cannot be marked clear. Needs at least 3 frames |

## 5. Error types (claims vs audit)

Only items that did not pass are listed; all 54 PASS items are `ok`.

| ID | Source | Verdict | Error type |
|---|---|---|---|
| C6 tire tracks | brief | FAIL | execution error |
| C18 streetcar stopped at a red signal | brief | FAIL | execution error |
| C25 left arm signal shows red | brief | FAIL | execution error (the report itself says "showing green": an openly reported departure from the brief, not a false claim) |
| C53 lighting matches the reference | brief | FAIL | execution error |
| C54 weather matches the reference | brief | FAIL | execution error |
| C40 tower rises above every other object | brief | FAIL | prompt error: in the reference both flanking towers also run off the top of the frame, so the brief's wording cannot be met together with "match the reference composition". The tower is present, left of centre, and placed as in the reference (axis x 0.390 vs 0.382, tip y 0.027 vs 0.023). No fix requested. |
| C8 red signal glow on the wet road | brief | UNREADABLE | execution error, not readable (road below the near signals is green; a red smear under a distant light shows only in LIFTED) |
| C17 pantograph touches the wire | brief | UNREADABLE | execution error, not readable (exists, found only at 3-6x enlargement) |
| C43 tower proportions | brief | UNREADABLE | not decidable: tower base hidden behind a building, as in the reference. Base-independent ratio 0.51 vs 0.50 in the reference and 0.49 from the brief's numbers. |
| C48 snow settled on roofs, ledges, streetcar roof | brief | UNREADABLE | execution error, not readable |
| C49, C50, C51 snowfall motion, 6 s loop, streetcar static | brief | UNREADABLE | delivery shortfall: 1 of 4 required frames |
| D2 streetcar window light on the snow | derived | FAIL | missing consequence |
| D7 contact bands at pole bases | derived | FAIL | missing consequence |
| D11 wire ending in mid-air | derived | FAIL | missing consequence |
| D1 lamp pools on the ground | derived | UNREADABLE | missing consequence, not readable |
| D13 snow on car roofs and branches | derived | UNREADABLE | too small to decide |

False claims: 0. Not readable (maker's report claims): 0. Execution errors: 5 FAIL plus 3 brief items that are not readable (C8, C17, C48). Prompt errors: 1 (C40). Missing consequences: 3 FAIL plus 1 not readable (D1). Not decidable: C43, D13. Delivery shortfall: C49-C51.

On the maker's report: all 24 claims that rest on it passed. Two passed narrowly and are recorded in the evidence: "warm street lamps" (C28: ivory, near neutral) and "distant cars with headlights" (C30: one pair of white points with no car body; the two visible cars show tail lights). The report is accurate about what was built, including the green signal; its weakness is what it leaves out: the brief's red light, tire tracks, pantograph, snow on roofs and the three missing frames are not mentioned.

Unrequested: none that hurts the image.

## 6. Fixes, in order of impact

1. **Symptom:** both near signal heads show green (arm head at (485,455), pole head at (183,715)); the wet road below them carries a green patch at x 0.225-0.244. The streetcar reads as standing at a green light, and the red glow asked for on the road is absent at normal exposure.
   **Target:** the top lamp of the arm head and of the pole head is lit red, the lower lamps dark; a red streak on the wet road on the vertical line below the arm head, readable as red at normal exposure (red channel clearly above green and blue in that patch, no lifting needed); a red tint on the pole and arm next to the head.
   *Hint:* the reference shows the red head at about x 0.245, y 0.46 and two red road streaks near x 0.31-0.33, y 0.88-0.97.

2. **Symptom:** the lower third is mostly white snow (bottom-row tile medians 0.375 / 0.460 / 0.382 against 0.316 / 0.320 / 0.228 in the reference; bottom-left corner 0.656 vs 0.196). The only dark lines in it are 4-5 uniform hairlines that read as rails; there are no tire ruts. Snow patches are clean white with jagged horizontal edges.
   **Target:** dark wet asphalt covers most of the road in the bottom third, with snow limited to the curb banks and a thin strip along the tracks; bottom-row tile medians within about 0.05 of the reference values; at least one pair of tire ruts visibly wider than the rail lines and irregular in width, running through grey slush toward the vanishing point; slush grey, not pure white.

3. **Symptom:** frame mean luminance 0.329 vs 0.262 in the reference, p95 0.727 vs 0.540; the right tower's lit windows are far brighter than in the reference (upper-right tile p95 0.595 vs 0.296); shadows are lifted (p5 0.124 vs 0.084).
   **Target:** whole-frame mean 0.24-0.29 and p95 0.50-0.60 from `measure.py`; upper-right tile p95 below 0.40; p5 at or below 0.10.

4. **Symptom:** the far street is a grey veil with points of light: near/far contrast 2.56 vs 1.29 in the reference, far-street contrast 0.081 vs 0.149. Flakes are round blobs of 6-25 px and denser than the reference's small streaked flakes.
   **Target:** near/far contrast between 1.2 and 1.7; storefronts and car bodies at the street end distinguishable at normal exposure; most flakes under about 10 px at 1920 wide with a few large blurred ones near the lens.

5. **Symptom:** the streetcar reads as plastic: flat red and grey fields with no reflection of the lamps or signals, passengers as flat grey cut-outs, the destination sign as blank amber blocks, a plain dark slab where bogies and wheels should be, stair-stepped window and door edges. Its lit windows (0.70) leave the snow beside it unchanged (0.58-0.66 beside vs 0.63-0.69 elsewhere).
   **Target:** a visible highlight or reflection of at least one street lamp on the body side or roof edge; wheels or bogie shapes visible under the skirt; smooth window and door edges at 3x enlargement; a band of road or snow alongside the windows at least 1.3x the luminance of the same surface 5 m further out, warm-tinted, also visible as a reflection on wet asphalt.

6. **Symptom:** the pantograph cannot be seen at frame size; it is a pale grey shape a few levels off the hazy building behind it at (820-930, 615-705), found only at 3-6x enlargement.
   **Target:** a pantograph arm and head readable at normal size as a distinct silhouette rising from the roof to the contact wire, as in the reference at about x 0.41-0.45, y 0.60-0.70.

7. **Symptom:** the tower pod is a flat saucer: 113 px wide for a 292 px tip-to-pod distance (0.39) against 0.29 in the reference, width/height 1.8 where the reference pod is about as tall as wide.
   **Target:** pod width divided by tip-to-pod-centre distance between 0.27 and 0.32; pod height at least 0.8 of its width; keep the current tip, SkyPod and pod-centre rows (their ratio already matches: 0.51 vs 0.50).

8. **Symptom:** neither pole base has a darker contact band (left at (205,945), right at (1775,945)), and no pole or the streetcar casts any shadow on the snow from any lamp.
   **Target:** a darker ring or band at each pole base visible at normal exposure; at least one soft cast shadow on the snow or road, falling away from the nearest lamp.

9. **Symptom:** one overhead wire ends in open sky at about (643,268); all wires are ruler-straight.
   **Target:** every wire end meets a pole, a building or another wire, or leaves the frame; long spans show a slight sag between supports.

10. **Symptom:** settled snow cannot be confirmed anywhere above ground level: parapets are grey or dark blue, the streetcar roof edge shows only a thin pale strip, sills cannot be told from white trim.
    **Target:** a white cap with visible thickness on the streetcar roof edge, on the parapets of the brick buildings and on ledges, as in the reference; walls stay bare.

11. **Symptom:** the pool under the near-left lamp is 1.1x the foreground snow and only separates in the DARKENED view.
    **Target:** ground under each near lamp at least 1.5x the luminance of the same surface between lamps at normal exposure (follows largely from fix 2 and 3).

12. **Delivery:** only one frame exists. Snowfall, the 6 s loop and the stationary streetcar cannot be judged.
    **Target:** the four frames the brief asks for (iTime 2.0, +1/30, +2/30, +3/30), plus one pair at iTime t and t+6.0 so the loop seam can be checked with `motion.py --loop`.

No revision prompt was requested; the targets above are written so they can be used as proof checks.

## 7. Version comparison

Not applicable: one version.

## 8. Taste notes (not part of the audit)

The composition is the strongest part: camera, tower placement and streetcar position sit within about 0.02 of the reference. The image reads as a clean stylised illustration rather than a photograph mainly because of the white ground and the flat streetcar.

## 9. Measurements

| Metric (`measure.py`) | frame.png | reference.png |
|---|---|---|
| mean luminance | 0.329 | 0.262 |
| p5 / median / p95 | 0.124 / 0.277 / 0.727 | 0.084 / 0.235 / 0.540 |
| dynamic range (p99-p1) | 0.754 | 0.704 |
| near black % / clipped % | 0.00 / 0.02 | 0.01 / 0.09 |
| flat tiles % | 10.9 | 18.0 |
| near over far contrast | 2.56 | 1.29 |
| colorfulness | 0.102 | 0.128 |

Frame regions (mean luminance): streetcar windows 0.695, body 0.498; snow beside streetcar 0.58-0.66; foreground snow 0.63; snow in front of headlights 0.79; wet road 0.272; wall near the streetcar lamp 0.36 vs 0.23 further away; pole near the green signal 0.307 vs 0.206.
Tower rows in the frame (px): tip 31, SkyPod 175, pod centre 323, lowest visible shaft row about 629; pod width 113.
Full numbers, sheet list and exact commands: `audit.md`. Raw script output: `measure_out.json`, `measure_tight.json`, `exposures_*.json`.

## Verdict

**FIX THEN SHIP.** Composition and object inventory match the reference (54 of 72 claims pass, no false claims in the maker's report), but the signal is green where red was required, the ground is white snow where the reference has dark wet asphalt with tracks, the streetcar reads as plastic and lights nothing around it, and motion cannot be judged at all from the single frame delivered.
