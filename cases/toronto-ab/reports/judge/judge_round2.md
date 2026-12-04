# Render Judge report: Toronto streetcar night snowfall, round 2

**Verdict:** REWORK (against the round 2 goal). Global tone, sky, the tower and the road reflections now sit close to the reference, but the frame is still identified as a render in under a second: the streetcar is a matte, faceted vector drawing with pictogram passengers, the buildings are blank slabs with painted amber window cards, the ground snow is smooth wax, and no lamp lights the snow in the air. No structural rebuild is needed; the next round is a material, detail and light-interaction round.

Judged without reading any shader source. Scratch crops (render left, reference right) and script output are in `judge_work/round2/`.

## What I see (before reading the maker's report)

1. A night street with a red, beige and black three-section tram on the right, a red signal on a pole on the left, a dark needle tower with a white ring pod and a light strip left of centre, and wires across a slate-blue sky.
2. Street-level corner view with a slight upward tilt; every landmark sits where it does in the reference.
3. The frame is now mostly dark with a few warm lamps and a bright tram, which is right, but the lamps are soft blobs and nothing in the air or on the walls responds to them.
4. Surfaces are single flat colours: the tram is matte with hard polygon edges, the tower block is a navy slab with identical amber four-pane windows, the snow banks are smooth cream mounds, the wet road is dark with white glitter speckle and several straight red bars.
5. A grey-mauve haze closes the street; snowflakes are soft round discs of many sizes, evenly bright everywhere, over a visible film grain.

## Round 1 findings: what landed

| # | Round 1 fix | Status | Evidence in round 2 |
|---|---|---|---|
| 1 | Lighting: cut ambient, build from local lights | **Partly** | Tone landed: frame mean 0.266 (ref 0.262, was 0.300), p5 0.073 (ref 0.084, was 0.114). Right tower p95 98 (target under 100). But the right tower overshot dark (mean 0.137 vs ref 0.174, median RGB 23,27,39 vs 39,42,46), and visible light pools are missing: no lit wall beside any lamp, no patches under the tram windows (track bed is one even beige, lum p5 to p95 70 to 163 vs 28 to 165 in the reference) |
| 2 | Rebuild the CN Tower | **Mostly landed** | Dark three-flank shaft with a light strip, underside of the pod visible as an ellipse, roof bulbs, lit SkyPod, red tip, emerges at y 0.60 (ref 0.62). Pod width 0.044 W (target 0.044), radome peak 228/255 = 0.89 (target above 0.85). Remaining mismatches in the tower section below |
| 3 | Road: mirror to rough wet asphalt with slush | **Partly** | Landed: no readable window panes in the road any more; snow-covered track bed; banks at the left corner. Not landed: the red reflection is five or six straight parallel bars (x 0.19 to 0.28, y 0.80 to 1.0) instead of one or two broken streaks; no tire tracks or slush ridges; road blacks lifted (p5 38 vs 24), highlights low (p95 159 vs 177); tile std 0.064 vs 0.096, unchanged from round 1 (0.065) |
| 4 | Streetcar material and detail pass | **Mostly not** | Landed: livery layout (red skirt, pale band, black window band, sweep at the cab), lit cab. Not landed: no specular streak anywhere on the body; pale band is beige-grey RGB 144,131,123 (target peak above 220); passengers are still identical bust pictograms, including standing ones in both doors; seats are flat red and blue blocks; body is still a faceted wedge |
| 5 | Snowflakes | **Partly** | Landed: soft round sprites, continuous sizes, faint large near discs. Not landed: no cone of bright flakes under the lamp behind the tram (crop `lampmid.png`); flakes are equally bright over dark walls and next to lamps |
| 6 | Building facades | **Partly, with a regression** | Landed: storey scale on the right tower roughly halved, most rooms dark, darker brick on the left. Regressed: right tower flat-tile share 28.4 % (ref 0.6 %, round 1 was 7.7 %, target under 2 %): the facade is now an empty navy slab. Lit windows are all the same amber card with a cross mullion (one grey). No balconies with depth, no glass guards, no fascia, door, awning or clutter on the left building |
| 7 | Snow accumulation | **Partly** | Landed: wire snow is broken, banks exist, tram roof dusted. Not landed: wire snow now reads as long, even white dashes (x 0.50 to 0.75, y 0.45 to 0.60); none on sills, signal heads, pole tops, the low building's roof edge or balcony slabs |
| 8 | Camera response and colour | **Mostly landed** | Frame mean and p5 on target; sky top median RGB 38,59,93 vs 44,67,98 (was 44,57,100): hue fixed, about 10 % dark. Grain present (sky high-pass std 3.2 vs 2.4 in the reference, slightly strong). Not landed: no starburst on the lamp behind the tram, no snow veil around lamps |
| 9 | Crane, trees, far street | **Not landed** | Crane is still a solid dark stick with a red ball; trees are straight stick fans with stair-stepped edges (left tree, x 0.13 to 0.17, y 0.60 to 0.75); no car bodies or pedestrians. Maker says so |

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Street lamps in snowfall | Dense cone of bright flakes below each lamp, starburst on the nearest ones, lit wall and pavement beside them | missing | Reference lamp at x 0.48, y 0.57: starburst plus a cone of hundreds of lit specks. Render lamp at x 0.465, y 0.515: a soft oval blob, flakes around it no brighter than over the sky | Fix 3 |
| Lit tram saloon | Cool-white window-shaped patches on the snow beside the tram; glass shows a bright interior with dark figures | partly | The strip beside the tram is evenly bright with no window rhythm. Window glass reads grey (RGB about 150,150,160) with grey figures: a lit saloon should be the brightest large area of the frame (reference window RGB about 183,170,152 up to clipped ceiling strips) | Fix 1 |
| Red signals | One or two broken red streaks under each head; red on nearby flakes and on the housing | partly | Five or six straight red bars on the road; signal head is flat yellow-orange with no shading or snow cap | Fix 4 |
| Steady snowfall | Snow on all up-facing surfaces; dirty, tracked slush on the road; clean snow where nobody drives | partly | Banks and track bed are covered but smooth and uniform beige (RGB 152,141,132; reference snow is patchy, 104,90,84 median with highlights to 250). No ruts, footprints or dirt | Fix 4, 7 |
| Wet road | Dark wet asphalt with stretched, broken glints | partly | Reflections are broken now, but the break-up is an isotropic white glitter speckle (lower centre, x 0.25 to 0.45, y 0.85 to 1.0) rather than streaks stretched toward the camera | Fix 4 |
| Snowfall and haze | Far lights soften, a pale veil lifts the lower sky | partly | Street haze works (far street mean RGB 119,107,110 vs 118,103,107). Lower sky beside the tower is darker than the reference: 72 to 83 vs 87 to 104 | Fix 3 |
| Wind | One shared drift direction | present | Track overlay `snow_tracks_sky.png`: all flakes step down-left | none |
| Tram stopped | No tram motion | present | Frame differences are flake- and grain-shaped only | none |

## Physics and motion

Frames judged: 4 at 1/30 s steps. motion.py region: sky 0.42,0.66,0.02,0.30 and full frame.

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Snow travels continuously | holds | motion.py: -2, +5 px per frame at 960 px width in sky and full frame (about 160 px/s). Its "in place" verdict (match 0.10 to 0.14) is the same multi-speed false alarm as in round 1; the four-colour overlay shows every flake as an ordered row of four positions | none |
| Fall larger than sideways sway | holds | Sideways share 29 % | none |
| Near flakes faster on screen | holds | Large discs step about 3 to 4 times farther than small specks in the overlay | none |
| Fall speed 0.5 to 1.5 m/s | not checkable | Layer distances unknown. A debug frame of one layer at a stated distance would settle it | |
| Flake shape matches shutter | breaks | Every flake is a round disc with no directional smear, even those moving 10 px or more per frame at 1920 px. Reference flakes are short soft streaks leaning with the wind, mostly 2 to 6 px, irregular | Fix 6 |
| Flakes brighten in light cones | breaks | See derived consequences | Fix 3 |
| Light is steady | holds | Mean brightness 0.2688, 0.2687, 0.2686, 0.2687 | none |
| Reflection below its source | holds | Red bars sit under the two signal heads; tram reflection under the tram | none |
| Fresnel and roughness on the road | partly | Mirror strength now varies in patches, but near-camera asphalt is as reflective as far asphalt and nothing falls to wet black | Fix 4 |
| Contact darkening | partly | Tram has a dark underside; poles, the tree and the corner building still meet the snow with a clean line and no drift or shadow | Fix 7 |
| 6 s seamless loop | not checkable | Only frames at 2.0 to 2.1 s were supplied. The maker's "iTime 0 and 6 byte-identical" is unverified by me; deliver frames at 0, 5.9667 and 6.0 next round | |

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | Composition and camera match the reference | Yes | Yes | Unchanged | ok | Signal, tram, tower axis and right tower all within about 1 % of the reference positions |
| 2 | Hard to tell apart from the reference photo | Yes | No | "Still reads as a render, not a photo" | execution error | See realism diagnosis. Maker's own assessment is accurate |
| 3 | CN Tower recognisable at a glance | Yes | Yes | Rebuilt | ok | Dark tapering shaft, ring pod seen from below, SkyPod, antenna with red tip: reads as the CN Tower immediately |
| 4 | CN Tower matches the tower in the reference | Yes | Partly | Lists pod liberties | execution error | Pod sits about 0.025 H too high and is about 20 % too short; decks, roof and upper shaft differ. Details below |
| 5 | Wet slushy asphalt with tire tracks | Yes | Partly | "rut and grain noise" | not readable | Wet patches and snow patches exist; no track pair or slush ridge can be pointed at |
| 6 | Snow along sidewalk edges | Yes | Yes | Claimed | ok | Banks at x 0 to 0.22, y 0.80 to 0.95 (too smooth, see fix 4) |
| 7 | Red signal glow reflected on the wet road | Yes | Yes | Claimed | ok | Red bars at x 0.19 to 0.28 (too regular) |
| 8 | Red-and-white three-section low-floor streetcar, stopped, right half | Yes | Partly | New livery | execution error | Three sections and livery layout present. "White" is beige-grey 144,131,123; body is a faceted wedge with a flat roof box; the reference car is rounded with a curved white arc |
| 9 | Lit interior, seated passengers as silhouettes | Yes | Partly | "simple silhouettes, some stand in the door glass" | execution error | Identical bust icons, two of them full height inside door leaves (x 0.385 and x 0.64); interior reads as grey glass over a white card |
| 10 | Headlights and destination sign glowing | Yes | Yes | Claimed | ok | "504 KING" sign, two white lamps and red-orange bars at the nose |
| 11 | Pantograph touching the overhead wire | Yes | Yes | Claimed | ok | Brightened crop `panto.png`: pan head sits on the snow-topped wire at x 0.405, y 0.63. Small at normal size but readable |
| 12 | Wires and hangers with thin lines of snow on top | Yes | Partly | "broken clumps" | execution error | Upper wires are good. Mid-ground wires carry long uniform white dashes that read as a dashed line; hanger clamp at x 0.51, y 0.18 is a fat dark capsule with a white blob |
| 13 | Brick corner building with warm lit shop windows | Yes | Partly | "plain lit panel" | execution error | Shop window (x 0 to 0.08, y 0.69 to 0.90) is an even amber panel with one mullion; upper window is a cream card with a cross. Left region flat tiles 14.4 % vs 3.8 % |
| 14 | Utility pole with signal arm showing red | Yes | Yes | Unchanged | ok | Pole x 0.14, head x 0.247 |
| 15 | Street lamps receding down the street | Yes | Yes | Claimed | ok | Lamp row x 0.15 to 0.22 |
| 16 | Vanishing street: headlights, red lights, bare trees in haze | Yes | Partly | "far cars are lights without bodies" | execution error | Lights present; no bodies, no people; far frontage is a row of flat peach and grey panels (x 0.28 to 0.36, y 0.74 to 0.80) |
| 17 | Dark glass tower with balconies and irregular lit windows | Yes | Partly | "no recesses, no room interiors" | execution error | Thin slab lines at the left edge only; no balcony depth, mullion grid or glass reflection. Flat tiles 28.4 % vs 0.6 % |
| 18 | Low brick building behind the streetcar | Yes | Partly | Not addressed | execution error | Grey-brown boxes with blank dark panels (x 0.40 to 0.70, y 0.38 to 0.62); no brick, windows, roof snow line or lit storefront |
| 19 | Construction crane | Yes | Partly | "solid members" | execution error | Solid stick with red ball at x 0.42 to 0.49, y 0.32 to 0.50 |
| 20 | Deep blue sky with faint warm glow near the horizon | Yes | Yes | Slate blue | ok | Top 38,59,93 vs 44,67,98; low sky 92,85,106 vs 94,89,108 |
| 21 | Snow falls across the whole frame | Yes | Yes | Claimed | ok | Motion table |
| 22 | Snow settles where real snow would | Yes | Partly | Lists missing places | execution error | Wires, banks, track bed, tram roof yes; sills, signal heads, pole tops, roof edges, balcony slabs no |
| 23 | 6 s seamless loop | Yes | Unsure | "byte-identical at 0 and 6" | not checkable | No loop frames supplied |
| 24 | Four 1920x1080 frames at the stated times | Yes | Yes | Claimed | ok | Four frames, correct size |

Maker claims checked against pixels:

- "Lamps have halos and two have star sprites": halos yes; no star is visible on any lamp at normal size. `not readable`.
- "Stronger lighting [of flakes] from nearby lamps": not visible in any crop. `not readable`.
- "The tower's upper shaft is still lighter than in the reference": I measure the opposite or equal (render 82 to 105 vs reference 96 to 138 at y 0.20 to 0.23). The real difference there is colour and structure, not brightness.
- "About 4.4 % of pixels change between f0 and f3": with grain, 29 % of pixels differ by more than 4/255 and 70 % by more than 1/255. Harmless, but the number depends on a threshold the report does not state.
- Region colour table: my numbers agree (whole frame 70,66,77).

Summary: 24 items, 11 ok, 11 execution errors, 0 false claims, 0 prompt errors, 1 not readable, 1 not checkable (round 1: 7 ok, 11 execution errors, 4 not readable, 2 unsure).

### CN Tower comparison (crops `tower.png`, `pod.png`)

| Aspect | Reference | Round 2 | Finding |
|---|---|---|---|
| Recognisable at a glance | | | Yes |
| Axis x | 0.380 | 0.378 | Matches |
| Tip y | 0.022 | 0.016 | Matches |
| Roofline where it emerges | 0.62 | 0.60 | Matches |
| SkyPod y | 0.154 | 0.147 | Matches |
| Pod vertical span (roof bulbs to radome bottom) | 0.249 to 0.330 (0.081 H) | 0.238 to 0.305 (0.067 H) | Radome is about 0.025 H too high and the pod about 20 % too short: it rides visibly higher on the shaft |
| Brightest radome rows | y 0.30 to 0.32 | y 0.27 to 0.28 | Same offset |
| Pod width | radome 0.044 W, decks above it 0.049 W | radome 0.044 W, decks 0.040 W and narrowing upward | Silhouette inverted: in the reference the dark decks overhang the radome and the roof is a dome; the render is a flat disc with a narrower cone-drum on top |
| Radome shape | Rounded doughnut, blue-white (RGB 166,179,216), blue inner rim | Flat-faced disc with a sharp lower edge, neutral white (175,178,184) | Needs a torus profile and a cooler colour |
| Roof bulbs | About 10 round warm points with small glows on a dark domed roof, equipment cluster above | Row of bright square tabs that read as windows on a vertical band | Wrong primitive |
| Deck band | Dark glass with a few sparse points | Two rows of dashes | Acceptable; dim it by half |
| Shaft width under pod / at roofline | 0.019 W / 0.031 W | 0.0165 W / 0.022 W | Base flare still about 30 % too narrow |
| Light strip | Thin, blue-white, 124 to 130 under the pod rising to 150 to 180 near the base | Uniform 203 to 210 from top to bottom, wider | About 1.6 times too bright in the upper half and too even; it now out-shines the pod |
| Upper shaft (pod to SkyPod) | Blue-lit concrete with structure, widening into the equipment cluster | Plain grey cone | Add blue up-light and the cluster |
| SkyPod and antenna | Small lit ring; blue-white lit mast (148,163,198) above it; thin dark upper antenna | Hard white block; chalk-white mast (149,156,168) with red bands | Shift to blue-white, shrink the block, soften |
| Edge quality | Slightly soft, flakes and haze in front | Razor edges | Add 1 px softness and haze |

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | present | Lamps, tram surroundings, walls | Overall exposure is right. Light sources still do not act on the world a viewer can see: no lit snow in the air, no pools on walls, no window patches on the snow, no cast shadows from poles or the tram |
| 2. Materials | severe | Tram, right tower, low building, snow | Tram paint is matte with zero specular response; glass everywhere is an opaque flat colour; snow is a smooth cream solid; brick is a faint print |
| 3. Micro detail and edges | severe | Right tower, low building, tram, poles, crane, trees | Large empty surfaces and razor polygon edges. Flat tiles: right tower 28.4 % vs 0.6 %, left 14.4 % vs 3.8 %, tram 3.7 % vs 1.3 %. Stair-stepped aliasing on tree branches and far rooflines |
| 4. Scale and proportion | present | Tram body, pod position, tree | Tram is a low wedge with a slab roof box; pod rides high; the tree beside the tram nose is a thick black fork as tall as the tram |
| 5. Camera | present | Whole frame | Grain and exposure are in. Missing: starbursts and bloom on lamps and headlights, highlight clipping (max in lamps is fine but glows are too soft and wide), any softness on distant geometry |
| 6. Atmosphere and depth | present | Sky, lamps | Street haze good (near/far contrast 2.11 vs 2.33). No snow veil lifting the lower sky; haze is not brighter around lamps |
| 7. Color and tone | present | Tram, snow, windows | Tram red is pinkish and bright (median 140,43,52 vs 103,34,31); snow is beige rather than neutral-cool with warm highlights; lit windows are one amber |
| 8. Motion and physics | present | Snow | Motion is correct; flakes are unlit bokeh balls without shutter smear |

## What still makes the frame read as a render, ranked, with fixes

All fixes are for a single-pass fragment shader with no textures. Each ends with the check I will apply next round.

1. **The streetcar is a matte vector drawing** (x 0.35 to 0.86, y 0.60 to 0.92; a quarter of the frame and the hero).
   - Shape: round the body. Use a rounded-box section with a large radius on the roof shoulders (about 0.35 m) and make the nose a smooth blend (`opSmoothUnion` of the cab with a tilted rounded box, or an ellipsoid cut) so no polygon facet edge is visible; replace the slab roof box with low rounded equipment housings. Curve the white arc with a circular-arc mask instead of straight segments.
   - Paint: add a clear-coat lobe on all painted panels: `specularGGX` at roughness about 0.12 times `fresnelSchlick` (F0 0.04) for each lamp, plus a reflected-sky/lamp gradient by reflect(rd, n).y. Deepen the red to linear albedo about (0.36, 0.02, 0.03) and raise the white to about 0.80 neutral.
   - Glass and interior: treat window pixels as a ray into a box room (interior mapping). Back wall cream at emissive level so the window band lands near RGB 185,170,150; two ceiling light strips that clip to white; seat backs as dark rounded blocks in rows, yellow poles as thin lines; 4 to 6 seated figures only, built from an ellipse head plus a shoulder blob, each with hashed height, lean and width, in near-black. Nobody inside the door leaves. Door glass is narrower and darker than saloon glass.
   - Windshield: dark glass (base about 0.03) with `fresnelDielectric` sky and lamp reflection and a dim cab seen through it; the driver is a dark shape, not a grey icon on a grey card.
   - Snow: a noisy white cap on the roof with a soft edge over the red, and dirty spray along the skirt.
   - Check: at least one specular streak with luminance above 200 on a red panel; tram red median within 15 of RGB 103,34,31; window band mean luminance above 150; no figure taller than seated height; tram flat tiles under 1.5 %; no straight facet edge visible on the nose in a 2x crop.

2. **Buildings are blank slabs with painted window cards** (right tower x 0.69 to 1.0; low building x 0.40 to 0.70, y 0.38 to 0.62; left building x 0 to 0.15; far frontage x 0.28 to 0.36).
   - Right tower: build the facade from a cell grid (about 3 m storeys, 3.5 m bays). Per cell: a projecting balcony slab (pale concrete edge that catches sky light, dark shadow under it), a glass guard with a faint Fresnel reflection of the sky, grey-blue mullions and spandrels at about 0.10 to 0.14 luminance, and glazing that reflects the slate sky (so dark cells are blue-grey, not black). Lift the facade so the median lands near RGB 39,42,46. Lit rooms through interior mapping: back wall, a ceiling line, one or two hashed furniture blobs, a hashed blind height, colour temperature hashed between warm 2700 K, neutral and a few cool, brightness hashed over a 4:1 range. About 15 to 20 % of cells lit, clustered irregularly.
   - Low building behind the tram: brick albedo with per-brick hash, punched windows with reveals, a white snow line on the parapet (reference x 0.57 to 0.93, y 0.54 to 0.58), and a two-storey cool-white glazed entrance behind the tram nose (reference x 0.72 to 0.83, y 0.58 to 0.72).
   - Left corner building: recess the windows (darken the reveal on the side away from the light, light the sill), add a dark fascia band with a small cool lit sign, a recessed door, and replace the amber shop panel with an interior: warm back wall, a few bright point lamps, dark shelf shapes. Add a bin and a parking sign post on the sidewalk.
   - Far street: replace the peach panel row with hashed small shopfronts, mostly dark, with a few bright signs; add two or three distant lit towers in the haze left of the CN Tower (reference x 0.14 to 0.33, y 0.45 to 0.65).
   - Check: right tower flat tiles under 3 % and mean 0.16 to 0.19; left region flat tiles under 6 %; at least three distinguishable window colour temperatures; a white roof line on the low building.

3. **Lamps do not light the air** (all lamps; most visible at x 0.465, y 0.515 and x 0.21, y 0.55).
   - Snow cone: for each flake layer, reconstruct the flake's world position from its layer distance and multiply its brightness by sum of lampIntensity x phase / d^2 with a downward cone factor; keep a base of only about 0.15. Add a dense extra layer of 1 to 2 px specks that is only visible inside lamp cones. Also add a faint analytic in-scatter cone (integrate 1/d^2 along the view ray, closed form for a point light) so the air glows under each lamp and the lower sky lifts.
   - Lamp head: shrink the soft glow to about a third of its radius, clip the core to white, and add a 6- or 8-ray star (product of thin angular lobes x 1/r falloff) on the two nearest lamps and the headlights.
   - Surfaces: each lamp must leave a visible pool on the wall, pole and sidewalk next to it, and poles and the tram must cast a soft shadow into that pool (one `softShadow` ray toward the nearest lamp is enough).
   - Tram spill: window-shaped cool patches on the track-bed snow, modulated by the window and pillar rhythm, falling off within about 3 m.
   - Check: mean flake brightness inside a 150 px circle below the lamp behind the tram at least 2.5 times that of flakes over the sky; star rays visible at normal size; lower sky beside the tower (x 0.40 to 0.415, y 0.40 to 0.58) at 87 to 104 luminance; track-bed luminance p5 to p95 widening to about 30 to 165.

4. **Ground: wax snow and glitter asphalt** (y 0.78 to 1.0).
   - Snow banks: remove the smooth terraced look (visible contour steps on the corner bank at x 0.12 to 0.22, y 0.82 to 0.92). Give snow a height field of fbm at two scales plus small clods, shade it with its own normal, add a cool shadow tint and sparse warm sparkle only toward lamps, and dirty it near the road edge (grey-brown slush, albedo about 0.25). Neutralise the beige: snow median near RGB 115,106,105 in light, darker elsewhere.
   - Track bed: thin snow with two dark wet wheel-path bands along each rail, tread texture (stretched noise along the travel direction), exposed dark patches, and visible steel rail lines.
   - Asphalt: replace isotropic glitter with anisotropic break-up: stretch the roughness noise about 8:1 along the view direction on screen, drop the white speckle amplitude by about half, let puddles go to near-black where they reflect dark sky. Add curved tire tracks turning at the corner (pairs of arcs, darker and smoother than their surroundings, with pale slush ridges at their edges). Collapse the red bars into one main streak per signal head with hashed gaps, width following roughness.
   - Check: road tile std at least 0.085 (ref 0.096, now 0.064); road luminance p5 at or under 28 and p95 170 to 185; a pair of curved tire tracks that can be pointed at; at most two red streaks per signal.

5. **CN Tower: match the reference pod** (x 0.35 to 0.41, y 0.0 to 0.60).
   - Move the pod down 0.025 H in frame (or stretch it downward) so the radome's brightest rows sit at y 0.30 to 0.32 and the roof bulbs at y 0.25. If the real 336 m pod base forbids it, raise the camera pitch or the tower scale slightly; state which.
   - Profile: radome as a torus (rounded, bulging) of radius 0.022 W; glass decks above it overhanging to 0.0245 W, then stepping in; a low dome roof; a dark equipment cluster above the dome.
   - Roof lights: about 10 round points, 2 to 3 px, warm, each with a small glow, on the dome rim. Remove the square tabs.
   - Colour: radome and SkyPod up-light blue-white (about RGB 166,179,216 on the radome), mast above the SkyPod the same blue-white, upper shaft lit blue from below.
   - Light strip: narrow it by about a third and grade it from about 125 luminance under the pod to about 180 near the roofline.
   - Shaft: widen the base flare to 0.031 W at the roofline.
   - Soften all tower edges by about 1 px and let haze reduce its contrast slightly.
   - Check: values in the tower table within 10 % of the reference column.

6. **Snowflakes are bokeh balls** (whole frame).
   - Shift the size distribution: about 85 % of visible flakes 2 to 5 px, 12 % 6 to 12 px, 3 % large and very faint (alpha under 0.12). Right now mid-size discs of 12 to 25 px dominate the sky.
   - Shape: stretch each sprite along its own screen velocity by speed x 1/60 s, add a hashed squash and rotation so no two are the same circle.
   - Lighting as in fix 3.
   - Check: no perfectly round disc over 10 px with alpha above 0.2; streak direction equals the motion direction from motion.py.

7. **Overhead and street furniture** (wires, hangers, poles, signal heads, crane, trees).
   - Wire snow: thin (1 to 2 px) continuous dusting with small hashed lumps, larger clumps only at splices and hangers; remove the long even dashes on the mid-ground wires. Hangers: thin dark fittings with a small insulator, not capsules.
   - Signal heads: shade the housing (darker underside, visor shadows), add a snow cap and a red tint on the visor; snow caps on pole tops and the mast arm.
   - Poles: wood grain or galvanised gradient, bands, a sign plate, drift at the base.
   - Crane: lattice jib and mast (`filteredGrid` mask on thin boxes), pale yellow-grey, snow on the jib, small white work light.
   - Trees: three branching levels with hashed angles and tapering twigs, thinner trunks, antialiased by distance-based smoothstep; snow on upper sides of branches.
   - Far street: dark car bodies under the headlights, two or three pedestrian silhouettes.
   - Check: see-through crane lattice; no stair-stepped edge in a 2x crop of the left tree.

8. **Camera finish** (final composite).
   - Reduce grain amplitude by about 25 % (sky high-pass std 2.4) and make it stronger in shadows than in highlights.
   - Distance-based softness: widen the antialias filter for geometry beyond about 60 m.
   - Raise the sky by about 10 % (top median near 44,67,98).
   - Check: sky grain std 2.2 to 2.6; frame mean 0.25 to 0.27; p5 0.075 to 0.09.

Also next round: deliver frames at iTime 0, 5.9667 and 6.0 so the loop can be judged.

## Version comparison (round 1 vs round 2, frame f0)

| Item | Better in | Why |
|---|---|---|
| Overall tone | Round 2 | Mean 0.266 vs 0.300 (ref 0.262) |
| CN Tower | Round 2 | Dark shaft, strip, underside of pod; round 1 was a chalk needle |
| Road reflections | Round 2 | No readable panes; round 1 was a mirror |
| Sky hue | Round 2 | Slate blue instead of violet |
| Snowflake sprites | Round 2 | Soft and varied instead of hard pills |
| Tram livery | Round 2 | Layout closer; still matte and faceted |
| Right tower | Mixed | Scale and darkness better in round 2; surface detail worse (flat tiles 28.4 % vs 7.7 %) |
| Wire snow | Round 2 on the upper wires, round 1 on the mid-ground wires | New dashes read as a dashed line |
| Crane, trees, far street | Equal | Unchanged |

## Taste notes (not part of the brief)

- The "504 KING" sign is still larger and more legible than the reference's short amber block; a smaller, slightly bloomed amber sign would sit closer to the photo.
- The pink haze around the upper red signal is wide; it will look better once it is replaced by lit flakes.

## Measurements

measure.py at 960 px width (full output: `judge_work/round2/measure.json`):

| Metric | Round 2 | Reference | Round 1 |
|---|---|---|---|
| Tone mean | 0.266 | 0.262 | 0.300 |
| Tone p5 / median / p95 | 0.073 / 0.238 / 0.584 | 0.084 / 0.235 / 0.540 | 0.114 / 0.263 / 0.613 |
| Dynamic range | 0.669 | 0.704 | 0.689 |
| Near/far contrast ratio | 2.11 | 2.33 | 1.78 |
| Colorfulness | 0.127 | 0.128 | 0.116 |
| Flat tiles, whole frame | 24.3 % | 18.0 % | 18.8 % |
| Tower region brightness / contrast | 0.299 / 0.109 | 0.332 / 0.088 | 0.328 / 0.113 |
| Road brightness / tile std | 0.383 / 0.064 | 0.350 / 0.096 | 0.351 / 0.065 |
| Tram tile std / flat tiles | 0.092 / 3.7 % | 0.119 / 1.3 % | 0.082 / 6.3 % |
| Right tower brightness / flat tiles | 0.137 / 28.4 % | 0.174 / 0.6 % | 0.241 / 7.7 % |
| Left building brightness / flat tiles | 0.209 / 14.4 % | 0.192 / 3.8 % | 0.262 / 16.9 % |
| Snow strip beside tram, tile std | 0.057 | 0.117 | 0.072 |

Region colour at 1920 px (median RGB; luminance p5 / p95, 0 to 255):

| Region | Round 2 | Reference |
|---|---|---|
| Sky top | 38,59,93 | 44,67,98 |
| Sky low left | 92,85,106 | 94,89,108 |
| Road foreground | 117,95,92; 38 / 159 | 100,76,72; 24 / 177 |
| Track bed | 152,141,132; 70 / 163 | 104,90,84; 28 / 165 |
| Corner bank | 117,102,95; 23 / 137 | 69,61,61; 24 / 155 |
| Right tower | 23,27,39; 13 / 98 | 39,42,46; 22 / 90 |
| Left brick | 41,25,30 | 34,23,20 |
| Tram red pixels | 140,43,52 | 103,34,31 |
| Sky grain (high-pass std) | 3.15 | 2.36 |

motion.py: -2, +5 px per frame (about 160 px/s at 960 px width), down with 29 % sideways share; flicker max step 0.0001 (steady); loop seam not measured (no loop-end frames).
