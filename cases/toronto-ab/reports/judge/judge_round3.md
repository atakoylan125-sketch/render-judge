# Render Judge report: Toronto streetcar night snowfall, round 3

**Verdict:** REWORK. Round 3 is a small step over round 2 (lamp stars, facade grid on the right tower, rounder pod, better flakes), but the frame is still identified as CGI at a glance: it is a direct-lit, shadowless, pin-sharp model with flat-colour surfaces, and the hero streetcar is still a vector drawing. The remaining gap is not tuning any more. With the real-time limit lifted, the next round should change the rendering method (shadows from every lamp, traced glossy reflections, a real interior behind the glass, lens blur, heavy supersampling) and add the missing geometry.

Judged without reading any shader source. Scratch crops (render left, reference right) and script output are in `judge_work/round3/`.

## What I see (before reading the maker's report)

1. A night street with a red, beige and black three-section tram on the right, a yellow signal head showing red on a pole at the left, a dark tower with a white ring pod left of centre and wires across a blue sky.
2. Street-level corner view with a slight upward tilt; every landmark sits where the reference has it.
3. Light comes from a few lamps with star rays and a bright tram, but nothing casts a shadow: poles, trees, banks and the tram all sit on evenly lit ground.
4. Surfaces are clean single colours with ruler-straight edges: the tram is flat red, beige and grey panels with pictogram passengers, buildings are boxes with a brick print and amber window cards, snow banks are smooth folded mounds, the road is dark with white glitter and several straight red bars.
5. A pale haze closes the street; snow is sparse, mostly small specks with a few soft blobs; the whole frame is equally sharp from the corner bank to the tower.

## Round 2 findings: what landed

| # | Round 2 fix | Status | Evidence in round 3 |
|---|---|---|---|
| 1 | Streetcar: round body, clear-coat paint, interior, windshield, roof snow | **Mostly not landed** | Landed partly: roof shoulder is rounder, red is slightly deeper (median 133,45,55, was 140,40,50; reference 100,27,25; target within 15: missed by 33 in red), roof has a pale cap, standing figures are gone from the doors, passengers vary a little. Not landed: no specular streak (brightest red-panel luminance 133, 99.5th percentile 87; target above 200; reference 148 with visible lamp streaks and sky sheen); nose is still a faceted wedge with straight creases (crop `tramnose.png`); window band is still grey glass (median 145,146,155, cool; reference 128,118,110 warm with clipped ceiling strips to 253) over flat grey bust icons and red and blue blocks; windshield is still a flat grey card (median 96,94,91; reference 63,63,62 with reflections and a visible cab) with a pictogram driver; tram flat tiles 3.3 % (target under 1.5 %, reference 1.3 %). New defect: a flat brown slab under the nose and skirt, as the maker reports |
| 2 | Buildings: facade cells, interior-mapped rooms, low building, left building, far street | **Partly** | Landed: right tower now has a mullion and slab grid and reflective panes, flat tiles 3.6 % (was 28.4 %, target under 3 %, reference 1.1 %), mean 0.179 (target 0.16 to 0.19), median 32,38,50 (reference 39,42,46, slightly blue). Rooms show a back wall and ceiling in close crops. Not landed: all lit rooms are the same empty amber box (R/B ratio p10 to p90 0.89 to 1.78, but that spread comes from one grey-white room; the reference mixes warm, neutral and cyan-white rooms with lamps, furniture and blinds, and peaks at 251 vs 179 here); no projecting balconies, glass guards or concrete piers; low building behind the tram is still blank grey-brown boxes with dark rectangles, no brick, no punched windows, no glazed entrance readable (crop `lampmid.png`, `rightground.png`); left region flat tiles 16.9 % (was 14.4 %, target under 6 %, reference 3.8 %): regressed; far frontage is still a strip of peach and grey panels (crop `farstreet.png`); no distant lit towers left of the CN Tower |
| 3 | Lamps light the air: flake cone, star, pools, shadows, tram spill | **Partly** | Landed: 6- to 8-ray stars on the two near lamps and the headlights are visible at normal size; lamp heads are small with a clipped core. Not landed: no cone of lit snow. Below the lamp behind the tram the render has 132 bright specks per 100k px, the reference has 4851; the render's glow is a symmetric halo (median luminance below vs above the lamp at 15 to 40 px: 148 vs 142; reference 141 vs 86, a downward cone). The few flakes there are about 2.3 times brighter than over the sky (target 2.5), so the brightness rule is nearly met, but there are far too few flakes for a viewer to see it. No cast shadow anywhere (maker says so). Lower sky beside the tower 79 to 97 (target 87 to 104, reference median 100): partly. Track-bed luminance p5 to p95 56 to 153 (target about 30 to 165, reference 27 to 161): not landed; no window-rhythm patches can be pointed at |
| 4 | Ground: snow relief, track bed, anisotropic asphalt, tire tracks, red streaks | **Mostly not landed** | Road tile std 0.062 (was 0.061; target at least 0.085; reference 0.094). Road luminance p5 40, p95 144 (target p5 at or under 28, p95 170 to 185; reference 40 / 168 in my region, with median 70 vs 95 here: the render road is a mid-grey film, the reference is mostly dark with bright streaks). Snow banks still read as smooth folded cloth with terrace lines (corner bank, x 0.12 to 0.22, y 0.82 to 0.95; luminance std 22.6 vs 47.0, p95 139 vs 194). Red reflection is still five or six parallel straight bars (x 0.19 to 0.28). No curved tire tracks. Landed: snow is more neutral (lower right 106,100,96 vs 104,92,89), rails are visible as lines |
| 5 | CN Tower pod | **Partly** | Landed: radome is a rounded ring with a visible inner rim, decks are wider than in round 2, roof lights are warm points, a small cluster sits above the roof, base flare is wider. Not landed: pod not moved (maker says so): radome bright rows y 0.267 to 0.300 vs 0.294 to 0.328 in the reference, pod span 0.066 H vs 0.080 H; light strip is still even, 168 to 179 from top to bottom (reference 122 under the pod rising to 182 at the roofline) and neutral (164,175,191 vs 109,131,163); radome is neutral white (226,228,230 vs 225,224,244); mast above the SkyPod is grey with wide red bands (115,119,135 vs 120,129,159); SkyPod is a hard white block; shaft edges are razor sharp against a soft reference. Roof lights are a continuous arc of tabs rather than about 10 separate points with glows |
| 6 | Snowflakes | **Mostly landed** | Size mix is now mostly small specks; large flakes are faint and smeared along the fall direction (overlay `snow_tracks_sky.png`). Remaining: density is about 2.5 times too low (sky: 91 vs 248 specks per 100k px; over the right tower 400 vs 1234), and flakes are still clean soft ovals rather than irregular clumps |
| 7 | Wires and street furniture | **Mostly not landed** | Landed: upper wire snow is a thin dusting; trees have bent branches. Not landed: crane is still a solid dark stick with a red ball (crop `crane.png`); hanger fittings are fat capsules with a white blob (crop `wires.png`); signal heads are flat yellow boxes with flat discs, no visors or snow caps; poles are smooth brown cylinders; trees are thick tube "antlers" with stair-stepped edges; no bin, signs, cars or pedestrians. Regression: the mid-ground span wires over the street (x 0.15 to 0.45, y 0.55 to 0.70) are now thick bright white lines that out-shine the lamps' surroundings |
| 8 | Camera finish | **Partly** | Landed: sky top 42,64,97 (reference 41,63,94); grain reduced (sky high-pass robust std 2.42, was 3.36, reference 1.96). Not landed: frame mean 0.285 (target 0.25 to 0.27, reference 0.262; round 2 was 0.266): overshot bright; no softness on far geometry; clipped pixels 0.02 % vs 0.12 % |
| + | Loop frames supplied | **Landed** | See physics table |

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Street lamps on poles | Each pole, tree, bank, signal head and the tram throws a soft shadow away from the nearest lamp; pools of light on walls and ground | missing | No shadow in the frame. Right pole and tree at x 0.83 to 0.92 stand on evenly lit snow; the tram has only a thin dark line under it | Fix 1 |
| Street lamps in snowfall | Dense cone of lit flakes under each lamp | missing | 132 vs 4851 specks per 100k px under the mid lamp; halo symmetric | Fix 5 |
| Lit tram saloon | Bright warm-white interior with clipped ceiling strips, hand rails, seats, dark seated people; window-shaped light on the snow beside the tram and on the snow bank | partly | Glass is a grey card; spill on the track bed has no window rhythm that can be pointed at | Fix 2, 1 |
| Glossy tram paint and glass at night | Lamp streaks, sky sheen and the red signal reflected in the body and windshield | missing | Brightest red panel pixel 133; no highlight anywhere on the body | Fix 2 |
| Headlights | Forward pool on the track bed, lit flakes in front of the nose | partly | Stars and a small glow; no pool on the ground in front of the tram | Fix 1 |
| Red signals | One or two broken streaks per head, red on housing and nearby flakes | partly | Five or six straight bars; housing unshaded | Fix 4 |
| Steady snowfall | Snow on every up-facing surface; tracked, dirty slush on the road | partly | Banks, roof, upper wires yes; sills, signal heads, pole tops, tree branches, mast arm, tram bumper no; road has no tracks | Fix 4, 6 |
| Wet road | Dark asphalt, streaked reflections of every lamp and of the tram windows | partly | Lamp reflections are faint; the tram's lit windows leave almost no reflection in front of the track bed | Fix 4 |
| Snowfall in air | Far objects soften and lose contrast | partly | Haze is right in the street (far street 138,115,115 vs 144,123,125), but edges stay razor sharp at every distance | Fix 3 |
| Wind | One drift direction | present | All tracks step down-left | none |
| Tram stopped | No tram motion | present | Largest block-average change between f0 and f3 is 1.7/255 | none |

## Physics and motion

Frames judged: 4 at 1/30 s steps, plus 3 loop frames (iTime 0, 5.9667, 6.0). motion.py region: sky 0.42,0.66,0.02,0.30 and full frame.

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Snow travels continuously | holds | motion.py: -2, +6 px per frame at 960 px width in the sky (about 190 px/s). Its "in place" verdict is the known multi-speed false alarm; the four-colour overlay shows each flake as an ordered row of four positions | none |
| Fall larger than sideways drift | holds | Sideways share 25 to 27 % | none |
| Near flakes faster on screen | holds | Large blobs step 3 to 4 times farther than specks | none |
| Flake shape matches shutter | mostly holds | Large flakes are smeared along their motion; small ones are dots, which is right | none |
| Flakes brighten and multiply in light cones | breaks | See derived consequences | Fix 5 |
| Fall speed 0.5 to 1.5 m/s | not checkable | Layer distances unknown | |
| Light is steady | holds | Mean brightness 0.2871 in all frames | none |
| Reflection below its source | holds | Red bars under the signal heads | none |
| Cast shadows | breaks | None in the frame | Fix 1 |
| Contact | breaks | Tram sits on a flat brown slab that extends past the nose (x 0.60 to 0.72, y 0.87 to 0.90); poles and trees meet the snow with a clean line; no wheels, bogie skirts or dark gap | Fix 2 |
| 6 s seamless loop | holds | iTime 0 and 6.0 are byte-identical. Step 5.9667 to 6.0 changes 0.30 % of pixels by more than 30/255, the same as f0 to f1 (0.32 %) and f2 to f3 (0.30 %): the seam is an ordinary step | none |
| Static bright disc | breaks | A hard white disc, about 11 px, sits at x 0.543, y 0.480 on the low building in all four frames (identical position): it is not a flake, has no fixture and lights nothing | Remove it or make it a wall lamp that lights the wall |

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | Composition and camera match the reference | Yes | Yes | Unchanged | ok | Landmarks within about 1 % of reference positions |
| 2 | Reads as a real night photograph, nothing looks like CGI | Yes | No | "The frame still reads as a render" | execution error | Realism diagnosis. The maker's own assessment is accurate |
| 3 | CN Tower recognisable; pod lit; proportions | Yes | Yes | Rebuilt pod | ok | Reads at a glance. Against the reference image the pod is 0.027 H high and 18 % short (see round 2 table, row 5) |
| 4 | Wet slushy asphalt with tire tracks | Yes | Partly | "No curved tire tracks" | execution error | No track pair can be pointed at |
| 5 | Snow along sidewalk edges | Yes | Yes | Two-scale bump | ok | Banks present; still read as smooth cloth |
| 6 | Red signal glow on the wet road | Yes | Yes | "still several bars" | ok | Present, too regular |
| 7 | Red-and-white three-section low-floor streetcar, stopped, right half | Yes | Partly | "Rounder body, clear-coat paint" | not readable | Three sections and livery present. The claimed clear coat produces no visible highlight (max red luminance 133). "White" band is beige 159,148,140; this matches the reference median (157,145,141), so the colour is now fine, but the reference band carries gradients and highlights and this one is flat |
| 8 | Lit interior with seated passengers as silhouettes | Yes | Partly | "still a bright simple backdrop" | execution error | Grey glass, pictogram busts |
| 9 | Headlights and destination sign glowing | Yes | Yes | Stars on headlights | ok | Sign and lamps glow |
| 10 | Pantograph touching the wire | Yes | Yes | Unchanged | ok | Pan head at x 0.405, y 0.63 on the wire |
| 11 | Wires and hangers with thin snow lines | Yes | Partly | "thin continuous dusting with occasional clumps" | execution error | Upper wires good. Mid-ground wires are solid bright white lines; no clumps at splices as in the reference; hangers are capsules |
| 12 | Brick corner building with warm lit shop windows | Yes | Partly | Interior-mapped rooms | execution error | Rooms have a back wall but are empty boxes; shopfront is an even amber pane with dark lumps; no fascia, sign, door or recess |
| 13 | Utility pole with signal arm showing red | Yes | Yes | Unchanged | ok | |
| 14 | Street lamps receding | Yes | Yes | Stronger lamps | ok | |
| 15 | Vanishing street with headlights, red lights, bare trees in haze | Yes | Partly | "no cars or pedestrians" | execution error | Two headlight dots, three red dots, one tree; no bodies; frontage is a panel strip |
| 16 | Dark glass tower with balconies and irregular lit windows | Yes | Partly | Reflective panes, clustered rooms | execution error | Grid and irregular lighting yes; balconies no (flat curtain wall with thin slab lines) |
| 17 | Low brick building behind the streetcar | Yes | Partly | "snow line on the parapet, cool-white glazed entrance" | not readable | The brick building at the far right has a snow line and one pale panel behind the tree; the mass directly behind the tram (x 0.40 to 0.70) is blank boxes |
| 18 | Construction crane | Yes | Partly | "pale lattice pattern as a material" | not readable | Crop `crane.png`: a solid dark capsule with a red ball; no lattice visible even at 3x |
| 19 | Deep blue sky with faint warm glow | Yes | Yes | Raised 10 % | ok | 42,64,97 vs 41,63,94 |
| 20 | Snow falls across the whole frame | Yes | Yes | Claimed | ok | Motion table; density low |
| 21 | Snow settles where real snow would | Yes | Partly | Lists what is missing | execution error | See derived consequences |
| 22 | 6 s seamless loop | Yes | Yes | "byte-identical; seam steps like any other pair" | ok | Confirmed from pixels |
| 23 | Frames at the stated times | Yes | Yes | Claimed | ok | |

Maker claims checked: the region colour table agrees with my numbers. "Each lamp has a soft cone of lit snow below it": `not readable` (halo is symmetric, no speck cone). "Flakes lit by nearby lamps about twice as strongly": true per flake (2.3 times), invisible because there are about 25 flakes in the cone. "Light strip graded brighter toward the base": not in the pixels (168 at the top, 179 at the bottom): `false claim`, minor. "Streetcar window spill follows the window and pillar rhythm": `not readable`.

Summary: 23 items, 11 ok, 9 execution errors, 3 not readable, 1 minor false claim outside the table, 0 prompt errors.

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | severe | Whole ground plane, tram, walls | No cast shadows and no occlusion: every object is lit as if nothing else existed. Lamps and the tram interior do not shape the ground. This is now the first thing that says "render" |
| 2. Materials | severe | Tram, glass, road, snow | Paint without reflections, glass as opaque colour, road as a noise film, snow as smooth plastic |
| 3. Micro detail and edges | severe | Tram, low building, left building, poles, signals, crane, trees | Primitive shapes with ruler edges. Flat tiles: left 16.9 % vs 3.8 %, tram 3.3 % vs 1.3 %, whole frame 23.8 % vs 18.0 % |
| 4. Scale and proportion | present | Tram, trees, pod | Tram is a long low wedge on a slab, with no bogies, bumper, mirrors or door frames; tree branches are as thick as the pole; pod rides high |
| 5. Camera | severe | Whole frame | Infinite depth of field and perfect sharpness. The reference has a soft far street, soft tower edges, bokeh on near flakes, bloom around clipped lights and slight lens softness. Shaft edge here spans the full contrast in about 3 px but with twice the contrast (113 vs 55); far rooflines are aliased |
| 6. Atmosphere and depth | present | Lamps, far street | Street haze is right; no volumetric cones; snow too sparse to veil anything |
| 7. Color and tone | present | Tram, road, windows | Frame mean 0.285 vs 0.262; tram red pinkish (133,45,55 vs 100,27,25); road is mid-grey (median luminance 95 vs 70) instead of dark with bright streaks; window band cool grey instead of warm |
| 8. Motion and physics | mostly fixed | Snow | Motion and loop are correct; density and lamp response are low |

## What gives the render away as CGI, ranked, with fixes

Real-time is no longer required, so each fix names the expensive method. All stay inside one fragment shader with no textures: put the whole image in a loop over N samples per pixel, with per-sample jitter of the pixel position, lens position, light position and reflection direction, and average in linear light before tone mapping. Keep snowfall time fixed per frame (or jitter it inside a 1/60 s shutter) so the 6 s loop survives.

1. **No shadows and no occlusion** (whole ground plane; tram; poles at x 0.14 and x 0.90; trees; banks; walls).
   - Trace a shadow ray from every shaded point to every lamp within range, the two headlights, the signal lamps and the tram windows. Treat each lamp as a small area (disc of about 0.3 m): jitter the target point per sample so penumbrae widen with distance. With 32 or more pixel samples one shadow ray per light per sample is enough.
   - Treat the tram window band as area emitters: sample a random point on a random window per pixel sample, trace a shadow ray, so the track bed and the snow bank get window-shaped patches broken by pillar shadows.
   - Add ambient occlusion from the sky term (8 to 16 cosine-weighted rays per pixel in total, or a 5-tap SDF occlusion) so the underside of the tram, the base of poles, wall-to-ground joints and the folds of the banks go dark.
   - Add one diffuse bounce at least for the ground under lamps (snow is albedo 0.8: walls next to lit snow should pick up a faint upward glow).
   - Check: a soft shadow of the right pole and tree on the snow that can be pointed at; a dark contact band under the whole tram (luminance p5 under the tram at or below 12; now 31, reference 8); track-bed luminance p5 to p95 about 30 to 160 with visible window patches; frame mean back to 0.25 to 0.27.

2. **The streetcar is still a flat vector drawing** (x 0.35 to 0.86, y 0.60 to 0.92).
   - Geometry: rebuild the nose as a smooth doubly curved shell (smooth union of ellipsoids and rounded boxes, large blend radius, no planar facets), with a raked, curved windshield, a separate lower bumper with a white panel under the red light bar, wrap-around black glazing band, and the white sweep as a circular arc. Add recessed door leaves with frames and rubber seams, panel seams, roof equipment pods, mirrors or cameras, a coupler cover, and bogie skirts with a dark gap and wheels at the ground. Remove the brown slab under the car.
   - Paint: clear-coat layer over the base colour. Trace a real reflection ray per sample (GGX lobe, roughness about 0.08 to 0.15, importance-sampled, Fresnel F0 0.04) into the scene so lamps, the sky gradient, the red signal and the lit snow appear in the body. Base red in linear about (0.30, 0.012, 0.012); white about 0.75.
   - Interior: model it, do not map it. A box saloon with a cream ceiling carrying two emissive strips bright enough to clip, grey floor, rows of seat shells, yellow stanchions and hand rails as thin cylinders, far-side windows showing the dark street, an amber interior sign. Passengers: 5 to 8 seated figures built from ellipsoid head, torso capsule, shoulders and a coat colour in dark greys and blues, lit by the ceiling strips so they read as dim people, not black or grey icons. Glass: dielectric with Fresnel reflection of the street plus transmission, a light dirt and condensation term, and snow specks stuck near the lower edge.
   - Windshield: dark dielectric showing the cab (console, seat, driver as a dim figure) with strong reflections of the sky and lamps, plus wiper arms.
   - Lamps: a red LED light bar with small white lamps inside it as in the reference, bloom from the camera pass rather than painted stars.
   - Snow: thin uneven cap on the roof and on the bumper ledge; grey salt spray along the skirt.
   - Check: at least one specular streak above 200 luminance on a red panel; red median within 15 of 100,27,25; window band median warm (R above B by 10 or more) with ceiling strips above 245; no straight crease on the nose in a 2x crop; tram flat tiles under 1.5 %; windshield median luminance 55 to 70.

3. **The camera is a perfect pinhole** (whole frame).
   - Supersample: 32 to 64 jittered samples per pixel with a Gaussian or Blackman-Harris pixel filter about 1.5 px wide. This removes the stair-steps on trees, wires and rooflines and gives the slight softness of a real lens.
   - Depth of field: thin-lens camera, aperture about f/2 on a 28 mm equivalent, focused on the tram nose (about 15 to 20 m). Sample the lens disc per pixel sample. The far street, the tower and the nearest flakes should fall softly out of focus; near flakes become true bokeh discs instead of painted blobs.
   - Bloom and glare: compute them from the HDR image, not as sprites. In a single pass, approximate by adding, for each known emitter, a point-spread function (sharp core plus 1/r^2 skirt plus 6 short diffraction rays) scaled by its HDR intensity and occluded by a visibility ray. Let lamps and headlights clip.
   - Sensor: tone map with a filmic shoulder, add luminance-dependent grain (robust std about 2.0 in the sky), a slight vignette, and 0.5 px chromatic softness at the corners.
   - Shutter: 1/60 s motion blur by jittering time per sample for the snow only.
   - Check: no stair-stepped edge in a 3x crop of the left tree or far rooflines; tower shaft edge contrast step spread over 3 to 4 px; clipped pixels 0.08 to 0.15 % (reference 0.12 %); sky grain robust std 1.8 to 2.2.

4. **Ground: mid-grey film road, cloth snow** (y 0.78 to 1.0).
   - Road: make the wet asphalt a real reflector. Per sample, trace a reflection ray with a GGX lobe whose roughness comes from a map: near 0.02 in puddles and wheel paths, 0.3 to 0.5 on slush and exposed aggregate. Perturb the normal with fine aggregate bumps stretched along the driving direction. The result should be long, broken vertical streaks under every lamp, the red signal and the tram windows, and near-black where the road mirrors dark buildings. Drop the white glitter speckle. Diffuse albedo of wet asphalt about 0.03 to 0.05.
   - Tire tracks: two or three pairs of dark wet bands, curved through the corner at the lower left and straight along the lane, with pale slush ridges (raised height, rough, albedo about 0.35) between and beside them, and a few cross-track smears.
   - Red reflection: with traced glossy reflection the five bars collapse on their own into one streak per signal lamp, broken by roughness.
   - Snow: displace it. Height field with wind-rounded forms at 1 m scale, clods and footprints at 10 to 20 cm, plough chunks at the bank edge, dirty grey-brown slush where it meets the road, and thin snow with dark wet patches on the sidewalk (the reference sidewalk is mostly wet pavement with snow patches, not a continuous bank). Shade with a wrap-diffuse or cheap subsurface term, cool in shadow, and sparkle only where the half-vector to a lamp lines up.
   - Track bed: thin snow, steel rail heads as bright glossy lines, darker wet strips beside the rails, slush ridge at the edge.
   - Check: road tile std at least 0.085 (now 0.062); road median luminance 65 to 80 (now 95) with p95 at least 165 (now 144); corner-bank luminance std at least 40 (now 22.6); at most two red streaks per signal; a curved track pair that can be pointed at.

5. **Snowfall is too thin and lamps do not light the air** (whole frame; lamps at x 0.465, y 0.515 and x 0.215, y 0.545).
   - Raise visible flake density about 2.5 times (sky target about 250 specks per 100k px at 1920 width; now 91). Most of the added flakes should be 1 to 3 px.
   - Make the flakes volumetric: march 40 to 80 depth slices, each with hashed flake positions, compute each flake's world position, light it with every lamp by inverse square, a forward-scattering phase function and a shadow ray, and blur it by the lens model from fix 3. Flakes near a lamp then form the dense bright cone seen in the reference without a special case.
   - Add fog in-scatter: integrate each lamp's contribution along the view ray (closed form for a point light in uniform fog, or 16 to 32 jittered steps with shadow rays) so the air glows below the lamp and poles cut dark shafts through it.
   - Flake shape: irregular clumps (two or three overlapping discs with hashed offsets), not clean ovals.
   - Check: at least 2000 specks per 100k px in the 150 px region below the lamp behind the tram (now 132; reference 4851); median luminance below the lamp at 15 to 40 px at least 1.4 times that above it (now 1.04; reference 1.64).

6. **Buildings and street furniture are primitives** (left building x 0 to 0.15; low building x 0.40 to 0.70, y 0.38 to 0.62; far street x 0.15 to 0.40, y 0.60 to 0.80; right tower; poles; signals; crane; trees; hangers).
   - Right tower: real geometry per bay: projecting balcony slabs with glass guards and a top rail, concrete piers, recessed glazing with mullions. Rooms as modelled or interior-mapped boxes with hashed contents: ceiling fixture, floor lamp point, sofa or table blob, blinds at hashed heights, curtains; colour temperature hashed among warm, neutral and cyan-white; brightness over a 6:1 range with a few rooms clipping (window peak now 179, reference 251). Glass reflects the sky and neighbouring lights by a traced ray.
   - Low building behind the tram: brick with mortar relief and per-brick tone, punched windows with reveals and sills, a parapet with rooftop railing and a snow line, a two-storey cool-white glazed entrance behind the tram nose with mullions and interior, a construction scaffold or hoarding edge under the crane.
   - Left corner building: recessed windows with stone sills and lintels, a cornice, a dark shopfront fascia with a small lit sign, a recessed door, a shop interior with shelves and pendant point lights, a second high-rise behind it with scattered lit windows (reference x 0 to 0.14, y 0 to 0.35 shows balconies and lit rooms; the render shows a blank dark slab).
   - Far street: individual shopfronts of hashed width and height, mostly dark with a few bright signs; two or three hazy lit towers left of the CN Tower; three or four car bodies with headlights or tail lights and their road reflections; a few pedestrian silhouettes; more red signals receding.
   - Poles and signals: galvanised or weathered wood poles with bands, brackets, a transformer or sign plates, a snow cap; curved mast arm; signal heads with visors, a dark back plate, lens rings, snow on top, red spill on the housing. Add a bin and a newspaper box on the right sidewalk and a no-parking sign.
   - Crane: true lattice (tower and luffing jib as boxes minus a repeated diagonal brace pattern, so the sky shows through), pale grey, with a small white work light and a cab.
   - Trees: thin tapering trunks, three or four branching levels down to 1 px twigs, snow on the upper sides.
   - Wires: make the mid-ground span wires thin dark lines with a faint dusting (they are bright white bars now); snow clumps at splices; hangers as thin fittings with small insulators.
   - Remove the static white disc at x 0.543, y 0.480.
   - Check: left region flat tiles under 6 % (now 16.9 %); right tower flat tiles under 2 %; at least three window colour temperatures visible at normal size; see-through crane; no white wire brighter than 140 luminance below y 0.55.

7. **CN Tower still differs from the reference tower** (x 0.35 to 0.41, y 0 to 0.60).
   - Lower the radome so its bright rows sit at y 0.294 to 0.328 and stretch the pod to 0.080 H. If the brief's 336 m base is kept as the anchor, scale the pod downward from the roof or lower the camera pitch slightly, and say which was chosen.
   - Grade the light strip from about 122 luminance under the pod to about 180 at the roofline and tint it blue (about 110,132,163 at the top).
   - Tint the radome blue-white (target 225,224,244), give the deck band glazing with sparse points, make the roof lights about 10 separate warm points with small glows, shrink and soften the SkyPod, tint the mast blue-white (120,129,159) with narrow red marks only.
   - Add concrete panel texture and a faint up-light on the shaft above the pod; the lens model in fix 3 handles the edge softness.
   - Check: the round 2 tower table values within 10 % of the reference column.

8. **Tone** (final grade).
   - After fixes 1 to 4, re-expose: frame mean 0.25 to 0.27, median 0.225 to 0.245, p5 0.075 to 0.09.
   - Warm the ground slightly: road foreground median near 89,66,63 (now 104,93,90).

## Version comparison (round 2 vs round 3, frame f0)

| Item | Better in | Why |
|---|---|---|
| Right tower | Round 3 | Facade grid and reflective panes; flat tiles 3.6 % vs 28.4 % |
| Lamps | Round 3 | Small clipped heads with stars |
| Snowflakes | Round 3 | Small, smeared, no bokeh balls; still sparse |
| CN Tower pod | Round 3 | Rounder radome, wider decks, warm roof points |
| Sky | Round 3 | Matches the reference top colour |
| Grain | Round 3 | 2.42 vs 3.36 (reference 1.96) |
| Overall exposure | Round 2 | Mean 0.266 vs 0.285 (reference 0.262) |
| Mid-ground wires | Round 2 | Round 3 turned them into bright white bars |
| Left building | Equal or round 2 | Flat tiles 16.9 % vs 14.4 % |
| Tram | Round 3, slightly | Rounder roof, no door figures; material, interior and nose unchanged in effect |
| Road and snow banks | Equal | Tile std 0.062 vs 0.061 |
| Crane, trees, signals, poles | Equal | Still primitives |

## Taste notes (not part of the brief)

- The "504 KING" sign is larger and crisper than the reference's short amber blocks; a smaller sign with bloom would sit closer to the photo.
- The pink haze around the upper signal is wider than in the reference; it should come from lit flakes and bloom.

## Measurements

measure.py at 960 px width (full output: `judge_work/round3/measure.json`; region statistics: `regions.json`; tower and lamp profiles: `tower_lamp.txt`):

| Metric | Round 3 | Reference | Round 2 |
|---|---|---|---|
| Tone mean | 0.285 | 0.262 | 0.266 |
| Tone p5 / median / p95 | 0.087 / 0.260 / 0.577 | 0.084 / 0.235 / 0.540 | 0.073 / 0.238 / 0.584 |
| Dynamic range | 0.657 | 0.704 | 0.669 |
| Near/far contrast ratio | 2.19 | 2.33 | 2.11 |
| Colorfulness | 0.118 | 0.128 | 0.127 |
| Flat tiles, whole frame | 23.8 % | 18.0 % | 24.3 % |
| Road tile std | 0.062 | 0.094 | 0.061 |
| Tram tile std / flat tiles | 0.102 / 3.3 % | 0.119 / 1.3 % | 0.092 / 3.7 % |
| Right tower brightness / flat tiles | 0.179 / 3.6 % | 0.173 / 1.1 % | 0.137 / 28.4 % |
| Left building brightness / flat tiles | 0.216 / 16.9 % | 0.192 / 3.8 % | 0.209 / 14.4 % |
| Snow strip beside tram, tile std | 0.067 | 0.098 | 0.057 |
| Clipped pixels (above 250) | 0.02 % | 0.12 % | 0.02 % |

Region colour at 1920 px (median RGB; luminance p5 / p95):

| Region | Round 3 | Reference |
|---|---|---|
| Sky top | 42,64,97 | 41,63,94 |
| Sky low, beside tower | 79,91,115 | 87,102,129 |
| Road foreground | 104,93,90; 40 / 144 | 89,66,63; 40 / 168 |
| Track bed | 142,132,125; 56 / 153 | 103,89,83; 27 / 161 |
| Corner bank | 118,103,98; 68 / 139 | 105,99,103; 33 / 194 |
| Right tower | 32,38,50; 17 / 105 | 39,42,46; 22 / 90 |
| Left brick | 51,28,33 | 40,26,22 |
| Tram red pixels | 133,45,55, max luminance 133 | 100,27,25, max luminance 148 |
| Tram window band | 145,146,155 | 128,118,110 |
| Windshield | 96,94,91 | 63,63,62 |
| Under-tram strip, luminance p5 | 31 | 8 |
| Sky grain (robust high-pass std) | 2.42 | 1.96 |

Snow specks per 100k px (bright blobs over a 9 px median background): sky 91 vs 248; below mid lamp 132 vs 4851; below left lamp 75 vs 2349; over right tower 400 vs 1234.

motion.py: -2, +6 px per frame in the sky at 960 px width (about 190 px/s), sideways share 25 %; flicker max step 0.0001; loop frames at iTime 0 and 6.0 byte-identical; seam step 0.30 % of pixels over 30/255 vs 0.32 % for a normal step.
