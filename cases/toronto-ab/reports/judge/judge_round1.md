# Render Judge report: Toronto streetcar night snowfall, round 1

**Verdict:** REWORK. The layout matches the reference well, but nobody would mistake the frame for the photo: every surface is flat-shaded untextured geometry, the CN Tower is a pale chalk needle with a thin disc instead of the dark, floodlit, heavy-podded tower in the reference, the road is a mirror, and the snowflakes are identical hard-edged pills.

Judged without reading the shader source. Scratch crops and script output are in `judge_work/`.

## What I see (before reading the maker's report)

1. A low-poly-looking night street: a red and grey three-section tram on the right, a red traffic light on a pole on the left, a pale needle tower left of centre, wires across a blue sky.
2. The framing is a street-level corner view with a slight upward tilt; tram, signal, tower and the right-hand tower sit where they do in the reference.
3. Light is even and soft: walls, tram body and tower shaft are all mid-grey to mid-bright, nothing falls into real darkness, and lit windows are flat cream rectangles that light nothing around them.
4. Materials are single flat colours with a faint brick grid; the road is a clean dark mirror carrying crisp reflections of window grids and long red and white streaks.
5. The air has a soft grey haze down the street and capsule-shaped blue-grey snowflakes of a few fixed sizes scattered evenly over everything.

## Derived consequences

| Item in scene | Consequence | Status | Evidence | Fix |
|---|---|---|---|---|
| Lit tram saloon windows | Bright cool-white spill on the snowy track bed and road beside the tram | missing | Reference: the snow strip beside the tram is the brightest ground in the frame. Render: the strip beside the tram is a uniform grey (median RGB 122,118,125), no patches under the windows | Add an area-light term from the window band: for ground points within about 4 m of the tram side, add window colour x clamp(1 - d/4) x N.L, modulated by the window/pillar pattern along the tram |
| Red traffic signal | Red tint on the mast arm, pole, housing and nearby falling flakes; broken red streak on the road below it | partly | A long red streak exists on the road (x 0.26, y 0.80 to 1.0) but it is a smooth, unbroken vertical bar; pole and flakes near the lamp are not tinted except for an analytic halo | Break the streak with the road's roughness/slush mask; multiply flake colour near the lamp by the lamp colour with 1/d^2 |
| Street lamps | Each lamp lights a cone of falling snow (flakes much brighter inside it) and a pool on the sidewalk and wall | missing | Reference lamp at x 0.48, y 0.57 has a starburst and a visible cone of lit snow. Render lamps (x 0.46, y 0.52; x 0.21, y 0.55) are soft blobs; flakes crossing them are the same blue-grey as flakes over the dark tower | Flake brightness = base 0.15 + sum over lamps of intensity / d^2 using the layer's virtual 3D position; add a small 4- or 6-point star sprite on the two nearest lamps |
| Lit shop and apartment windows | Interior visible (furniture, lamps, depth), light patch on the sidewalk | missing | Left shop window (x 0 to 0.07, y 0.72 to 0.85) and all tower windows are flat cream panels with a soft gradient, no interior, no spill on the sidewalk | Interior mapping (fake room box per window cell) with per-cell hash for colour temperature, brightness and blind height; add sidewalk spill below shopfronts |
| Wet road | Wet asphalt darkens, reflects sources as rough, broken, vertically stretched glints; slush and snow patches stay matte | breaks | Render road is mirror-like everywhere; reflections of individual window panes are readable (x 0.35 to 0.47, y 0.80 to 1.0). Road p95 brightness 204 vs 122 in the reference; road tile std 0.057 vs 0.094 (reference is rougher in texture but darker in highlights) | See fix 3 |
| Steady snowfall | Snow settles on every up-facing surface: roofs, ledges, sills, balcony slabs, signal housing, pole top, tram roof, curb banks | partly | Thin snow lines on wires and a pale tram roof are present. No white snow banks at the corner (reference: bright snow piles at x 0.08 to 0.17, y 0.83 to 0.90), no snow on sills, cornice, balcony slabs, signal head or the low building roof (reference: white roof line at x 0.57 to 0.93, y 0.54 to 0.58) | Snow mask = smoothstep on normal.y plus noise, with a thickness bump and rounded edge; force it on for roof edges, sills, signal top; make curb banks lumpy and near-white |
| Snowfall + haze | Distance fades faster; far lights soften | present | Far street (x 0.15 to 0.35, y 0.55 to 0.80) fades to grey; near/far contrast ratio 1.64 (reference 1.48) | none |
| Wind | All flakes share one drift direction | present | Track overlay `judge_work/snow_tracks_sky.png`: all flakes move down and slightly left | none |
| Tram stopped at red | Tram does not move | present | Full-frame difference f0 vs f3 changes only 4.2 % of pixels, all flake-shaped | none |

## Physics and motion

Frames judged: 4 at 1/30 s steps. motion.py region: sky 0.42,0.66,0.02,0.30 and full frame.

| Rule | Status | Evidence (frames, region, measured vs expected) | Fix |
|---|---|---|---|
| Snow falls continuously, travelling, not blinking in place | holds | motion.py verdict was "in place" (match strength 0.11 to 0.14), but that is a tool false alarm caused by layers moving at different speeds. My colour-coded 4-frame overlay shows every flake as an ordered row of four positions moving down-left. Sky median displacement -2, +6 px per frame at 960 px width | none |
| Fall far larger than sideways sway | holds | Sideways share 25 to 33 % | none |
| Near flakes faster on screen than far | holds | In the overlay large flakes step about 3 to 4 times farther per frame than small ones | none |
| Fall speed about 0.5 to 1.5 m/s | not checkable | Layer distances are unknown, so px/s cannot be converted. Settle it with a debug frame of one layer at a stated distance | |
| Flakes pass behind near objects | holds (weakly checkable) | Small flakes do not appear over the tram body in front of it in excess; large near flakes cross everything, as they should | none |
| Flakes brighten in light cones, fade outside | breaks | Flakes over the dark right tower, the sky and next to lamps have the same brightness and colour | Fix 5 |
| Flake appearance (blur, shape) | breaks | Every flake is the same vertical capsule with a hard edge and flat fill, in about four discrete sizes (see `judge_work/r_wires.png`). Reference flakes are irregular, soft, mostly 1 to 3 px, with a few large, very faint out-of-focus discs | Fix 5 |
| Light is steady | holds | Mean brightness 0.3039, 0.3038, 0.3039, 0.3039; max step 0.0001 | none |
| Reflection sits below its source | holds | Red streak sits under the signal; tram window reflection sits under the tram | none |
| Reflection strength follows Fresnel and roughness | breaks | Same mirror strength near the camera (steep angle) as far away; no rough or dry or snow-covered areas in the driving lane | Fix 3 |
| Contact darkening | partly | Tram has a dark underside band, but poles and the corner building meet the ground with no occlusion or snow build-up | AO into ambient only; snow drift at bases |
| 6 s seamless loop | not checkable | Needs frames at iTime 0 and 6 (and 5.9667). The maker's byte-identical claim is unverified by me | Ask for those frames next round |

## Brief audit

| # | Item (checkable) | Requested | Delivered | Maker claimed | Error type | Evidence |
|---|---|---|---|---|---|---|
| 1 | Composition and camera match the reference | Yes | Yes | "Landmarks within a few percent" | ok | Signal head x 0.247 vs 0.245; tram spans x 0.355 to 0.85 vs 0.35 to 0.83; tower axis x 0.376 vs 0.380 |
| 2 | Hard to tell apart from the reference photo (realistic light, materials, depth) | Yes | No | Lists gaps honestly | execution error | See realism diagnosis; reads as a stylised low-poly render at first glance |
| 3 | CN Tower recognisable at a glance and matching the reference tower | Yes | Partly | "Analytic silhouette with real heights, pod floodlit" | execution error | Recognisable as "a needle tower with a disc", not as the reference tower. Details in "CN Tower comparison" below |
| 4 | Tower position and size in frame | Yes | Partly | "about 890 m away, left of centre" | execution error | x position correct. Visible tower spans y 0.03 to 0.48 (45 % of frame height); reference 0.02 to 0.62 (60 %). Shaft width at the roofline 0.015 W vs 0.031 W |
| 5 | Wet slushy asphalt with tire tracks | Yes | Partly | "wheel paths and slush" | not readable | Faint darker bands exist in the mirror, but no slush texture, no ruts with ridges; the road reads as polished stone |
| 6 | Snow along sidewalk edges | Yes | Partly | "ploughed banks along the curbs, snowy sidewalks" | not readable | Sidewalk is pale grey-lilac with a faint ripple; no white banks. Reference has bright lumpy piles at the corner |
| 7 | Red signal glow reflected on the wet road | Yes | Yes | Claimed | ok | Red streak x 0.26, y 0.80 to 1.0 (too smooth, see fix 3) |
| 8 | Red-and-white three-section low-floor streetcar, right half, stopped | Yes | Partly | Claimed, with "nose is simpler" | execution error | Three sections and bellows present. Livery is red and mid-grey, not white (grey band about RGB 145,146,155; reference white band reaches 245). Missing the curved white swoosh around the cab, the red lower skirt panels, glossy paint |
| 9 | Lit interior with seated passengers as silhouettes | Yes | Partly | Claimed | execution error | Interior is a flat white backdrop with identical grey bust icons, many of them standing height in the doors; reads as pictograms. Reference shows seats, poles, ceiling light strips and a few dark seated people |
| 10 | Headlights and front destination sign glowing | Yes | Yes | Claimed | ok | "504 KING" dot-matrix sign and lamps at the nose are visible. Windshield is opaque black with no cab interior, which the reference shows |
| 11 | Pantograph touching the overhead wire | Yes | Unsure | Claimed | not readable | A thin dark pantograph is at x 0.39, y 0.63 on the rear section; contact with a wire cannot be confirmed at this size. A crop at 4x with wires highlighted would settle it |
| 12 | Wires and hangers crossing the upper frame diagonally with snow on top | Yes | Partly | Claimed, "thinner and snow lumps smaller" | execution error | Wires cross correctly. Snow is a smooth, uniform pale stripe; hangers are fat smooth capsules. Reference has lumpy broken clumps concentrated at splices and hangers |
| 13 | Brick corner building with warm lit shop windows, left | Yes | Partly | Claimed | execution error | Present but too bright and too clean: left region mean brightness 0.25 vs 0.175 in the reference. Brick is a printed grid on a flat wall, no recess, no awning, no signage, no door |
| 14 | Utility pole with traffic-light arm showing red | Yes | Yes | Claimed | ok | Pole x 0.14, arm and red head at x 0.247, y 0.44 to 0.51. Second lower signal present |
| 15 | Street lamps receding down the street | Yes | Yes | Claimed | ok | Lamp row x 0.17 to 0.22, y 0.54 to 0.76 |
| 16 | Vanishing street with car headlights, red lights, bare trees in haze | Yes | Partly | "far cars are light sprites only" | execution error | Lights are there; no car bodies, no pedestrians; trees are a few straight sticks ("a few capsules each") |
| 17 | Dark glass residential tower with balconies and irregular lit windows, right | Yes | Partly | Claimed | execution error | Window and storey scale is wrong: lit panes are about 90 px tall where the reference shows about 35 to 60 px per storey, so the building reads as a small toy block. Region brightness 0.238 vs 0.176, contrast 0.155 vs 0.09, p95 152 vs 87. No balcony depth, no glass guards, all lit panes the same cream colour |
| 18 | Low brick building behind the streetcar | Yes | Partly | Claimed, roofline slope admitted | execution error | A dark near-black slab sits behind the tram nose; no snow-topped roof edge, no lit glazed storefront as in the reference (x 0.72 to 0.83, y 0.58 to 0.72) |
| 19 | Construction crane behind it | Yes | Partly | "solid members, not a lattice" | execution error | Dark solid stick figure at x 0.42 to 0.49, y 0.32 to 0.48. Reference crane is a pale lattice jib catching light |
| 20 | Deep blue sky with faint warm glow near the horizon | Yes | Partly | Claimed | execution error | Sky top median RGB 44,57,100 vs 42,65,96 in the reference: brightness right, hue too violet and too clean. The lower sky goes pink-mauve; the reference stays slate blue with a grey snow veil |
| 21 | Snow falls continuously across the whole frame | Yes | Yes | Claimed | ok | See motion table |
| 22 | Snow settles where real snow would | Yes | Partly | "mask driven by orientation and noise" | not readable | See derived consequences |
| 23 | Real-time 6 s seamless loop | Yes | Unsure | "iTime 0 and 6 byte-identical" | not checkable | Not checkable from the delivered frames |
| 24 | Four 1920x1080 frames at the stated times | Yes | Yes | Claimed | ok | Four frames, 1920x1080, only flakes differ |

Summary: 24 items, 7 ok, 11 execution errors, 0 false claims, 0 prompt errors, 4 not readable, 2 unsure or not checkable. The maker's report is honest about its gaps; nothing it claims is contradicted by the pixels, but several claimed features do not read at normal size.

### CN Tower comparison (render vs reference)

Crops: `judge_work/r_tower.png`, `judge_work/f_tower.png`.

| Aspect | Reference | Render | Finding |
|---|---|---|---|
| Position | Axis at x 0.380 | Axis at x 0.376 | Matches |
| Size in frame | Tip y 0.02, emerges from the roofline at y 0.62 | Tip y 0.03, roofline at y 0.48 | Visible tower is a quarter shorter; roofline in front of it is too high and the tower is about 15 % too small |
| Shaft width | 0.031 W at the roofline, 0.018 W under the pod; clear flare toward the base | 0.015 W at the roofline, 0.013 W under the pod; almost a straight tube | Shaft half as wide as it should be; no taper |
| Shaft form | Three-winged (Y plan) concrete shaft: reads as two dark flanks with a recessed centre | Round tube with one soft cylindrical highlight | Wrong cross-section |
| Shaft lighting | Dark grey concrete, about as dark as the sky or darker (about 0.30 vs sky 0.33), with one thin, bright, cool-white vertical light strip up the centre | Uniformly pale (0.55 to 0.60) against a sky of 0.25 to 0.33 | Biggest mismatch: a chalk-white tower instead of a dark tower with a light strip. This is what makes it look like clay |
| Main pod shape | Heavy, about 0.045 W wide and 0.08 H tall: bright white radome ring at the bottom seen from below as an ellipse with a dark centre, darker stacked glass decks above it widening then stepping in, a ring of small warm point lights on the roof, equipment cluster above | Thin disc about 0.036 W wide and 0.03 H tall with horizontal stripes on its upper face, as if seen from level or above; flat white underside | Pod is about 2.5 times too thin and has the wrong viewing angle. From a street about 900 m away the pod is seen from roughly 20 degrees below, so the underside must show |
| Pod brightness | Radome ring peaks at 0.87 to 0.90 with a soft halo in the snowy air; the brightest thing in the sky | Peaks at 0.78, no halo | Too dim relative to its own shaft, no glow |
| SkyPod | Small lit ring with a dark band below, on a narrower dark shaft | Pale rectangular block | Wrong shape and lighting |
| Antenna | Dark lower mast, white-lit upper section, red beacons at mid and tip | Thin pale needle, faint pink dot | Missing the lit upper section and the red tip |
| Atmosphere | Slight haze softening, flakes in front | Crisp, clean edges | Needs a little haze and glow |

## Realism diagnosis

| Cause | Status | Where | What I see |
|---|---|---|---|
| 1. Light | severe | Whole frame | Flat ambient everywhere. Brick walls, tram body, tower shaft and sidewalks sit at the same mid level. No surface is lit by a nearby lamp or window, no cast shadows, windows are painted-on emission. Frame mean 0.300 vs 0.262 and p5 0.114 vs 0.084 in the reference: shadows are lifted |
| 2. Materials | severe | Tram, buildings, road | One flat colour per object. Tram paint is matte with no clear-coat reflections of the lamps; glass is opaque; brick is a faint grid; road is a uniform mirror |
| 3. Micro detail and edges | severe | Buildings, tram, crane, trees, poles | Razor-straight edges, large blank surfaces, no recesses, frames, signage, cables, clutter. Right tower flat tiles 6.9 % vs 1.3 % in the reference; tram 5.3 % vs 0.3 % |
| 4. Scale and proportion | present | CN Tower, right tower, tram | Tower pod and shaft proportions (above); right tower storeys and windows about twice too large; tram reads long and low with a tiny cab face |
| 5. Camera | present | Whole frame | Framing is right. But no bloom or starburst on lamps and headlights, no grain, no highlight roll-off, everything in perfect focus except the pill flakes |
| 6. Atmosphere and depth | present | Street canyon, sky | Distance haze works down the street. The haze has one flat grey-pink colour and is not brighter around lamps; the sky has no snow veil |
| 7. Color and tone | present | Sky, tram, windows | Sky too violet; all lit windows one cream colour; tram red is dusty pink-red in light (the reference red is deep and saturated and falls to near black in shadow); whites are grey |
| 8. Motion and physics | present | Snow | Motion itself is correct; flake shape and lighting are not (identical capsules, unlit) |

## Fixes, in order of impact

1. **Lighting model: stop lighting everything with ambient** in **the whole scene**: cut the hemisphere/ambient term to roughly a quarter and build the picture from local lights instead. Loop over the visible sources (street lamps, signal heads, tram window band, shopfronts, headlights) and add albedo x colour x N.L / d^2 on every hit, with `calcAO` multiplied into the ambient part only. Give the tram windows and shopfronts an area-light spill on the ground and on the tram-side snow. Next render should show: brick walls and the right tower mostly near-black (left region mean about 0.17, right tower mean about 0.18, p95 under 100), bright pools on walls and pavement next to each lamp, and a bright patch on the snow strip beside the tram.

2. **Rebuild the CN Tower from the reference crop** in **the tower function, x 0.33 to 0.43**: (a) shaft: three-wing section, e.g. an SDF of three thin boxes at 120 degrees smooth-unioned with a hexagonal core, tapering from about 30 m half-width at the base to about 12 m under the pod, plus a base flare; (b) shade the concrete dark (albedo about 0.25, lit only by sky glow so it sits at or just below sky brightness) and add an emissive vertical strip about 2 m wide up the camera-facing recess from the base to the pod; (c) main pod: revolve a profile (`opRevolve`) with a white radome torus at 336 to 344 m (radius about 18 m, emissive, the brightest element), stacked glass decks 344 to 358 m stepping out to about 22 m radius and back in, a roof at about 365 m with a ring of 20 to 30 small warm point lights, and render the underside so it shows as an ellipse from below; (d) SkyPod as a short lit ring at 447 m on a narrower shaft; (e) antenna: dark lattice-grey lower part, emissive white upper third, red beacon at the tip and at mid height; (f) add an analytic halo exp(-d^2) around the radome and cap the fog on the tower so it stays readable; (g) scale and place it so the tip is at y 0.02, the radome at y 0.31 to 0.33 and the tower emerges from the roofline at about y 0.60, which needs the mid-ground buildings below it lowered. The reference pod is heavier than the real 20 m band suggests; where the brief's real heights and the reference disagree, keep the real heights for the tip, SkyPod and pod base and let the pod body and roof structure fill 336 to about 370 m. Next render should show: shaft darker than or equal to the sky with one bright strip; pod at least 0.044 W wide and 0.07 H tall with a visible elliptical underside; radome peak above 0.85 with a soft halo.

3. **Road: from mirror to wet rough asphalt with slush** in **the lower third**: drive roughness with two scales of `fbm` (0.08 in wheel-path puddles to 0.6 on slush), and perturb the reflection normal with a high-frequency noise so reflections break into vertical glint clusters instead of readable images (blur or jitter the mirror ray by roughness, or take 4 jittered reflection samples). Add snow/slush coverage as matte, bright, lumpy patches between the wheel paths and along the centre line, dark wet ruts with raised slush ridges on their edges, and a white, snow-covered track bed with two dark rail lines. Apply Fresnel so reflection strength rises toward the horizon and drops near the camera. Next render should show: no readable window panes in the road, road p95 near 120 to 140, a broken red streak under the signal, white track bed, white snow banks at the left corner.

4. **Material and detail pass on the tram** in **x 0.35 to 0.86, y 0.60 to 0.92**: make the band real white (albedo about 0.85) and the red deep (sRGB about 190,25,30 before lighting); add a clear-coat lobe (`specularGGX` at roughness about 0.15 plus `fresnelSchlick`) so lamps streak along the side; add the curved white swoosh around the cab, red lower skirts with panel seams (`opEngrave` or `filteredStripes`), black window band with rounded window cut-outs. Interior: replace the flat white card with interior mapping showing seat backs, yellow poles, two ceiling light strips and only 4 to 6 seated dark figures at seat height with varied shapes. Make the windshield glass (`fresnelDielectric`) with a dim cab interior behind it. Next render should show: specular streaks on the tram side, a white band peaking above 220, seats visible, no standing pictogram figures.

5. **Snowflakes** in **all snow layers**: replace the capsule with a soft round sprite, exp(-r^2/s^2), with per-flake hash for size (continuous, not four steps), slight irregular squash and brightness. Motion blur only as a short soft streak, length = screen speed x shutter. Near-lens flakes become large, very faint discs (alpha about 0.1 to 0.2). Light them: brightness = small base + sum of lamp intensity / d^2 at the flake's layer position, so flakes flare white near lamps and headlights and nearly vanish against dark walls. Roughly triple the count of 1 to 2 px far flakes. Next render should show: no hard-edged pills, a visible cone of bright flakes under the lamp behind the tram, faint specks elsewhere.

6. **Building facades** in **the left corner building and the right tower**: halve the storey height of the right tower (about 3 m per floor, about 45 px at this distance), cut windows into the wall as real recesses or at least a normal-mapped reveal with a dark frame, add projecting balcony slabs with glass guards and a shadow under each, and vary the lit rooms per cell with `hash`: 70 % dark, the rest split between warm, neutral and a few cool, with different brightness and blind heights, plus interior mapping. On the left building add a darker brick (albedo about 0.12, per-brick variation), a storefront fascia with a small lit sign, a recessed door, an awning and street clutter (bin, post). Next render should show: right tower windows about half the current size and mostly dark, flat-tile share under 2 %, no blank cream panels.

7. **Snow accumulation** in **roofs, ledges, sills, signal heads, pole tops, curbs, the low building roof**: add a snow layer wherever normal.y is above about 0.6, with a rounded thickness and noise-broken edge, near-white albedo with a slight blue shadow tint; make wire snow lumpy (noise along the wire length that goes to zero in gaps) with bigger clumps at hangers and splices; add drifts at the base of poles and walls. Next render should show: a white line on the low building's roof edge and on the cornices, lumpy broken snow on the wires, white banks at the corner.

8. **Camera response** in **the final composite**: add an analytic bloom and a small star sprite on the nearest lamps, the signal and the headlights; add `filmGrain` and keep the vignette; lower exposure about 0.15 stop so frame mean lands near 0.26. Shift the sky from violet toward slate blue (target top about RGB 42,65,96) and add a faint grey snow veil that brightens around lamps. Next render should show: frame mean 0.25 to 0.27, p5 under 0.09, a starburst on the lamp behind the tram.

9. **Crane, trees, far street** in **the mid-ground**: make the crane a lattice (`filteredGrid` on thin box members) in pale grey-yellow catching light, with a snow-dusted jib; give trees two or three levels of branching with jittered angles and thin twigs; add dark car bodies under the headlight sprites and one or two pedestrian silhouettes. Next render should show: a see-through lattice jib, branching trees, car shapes.

## Version comparison (if two versions)

Not applicable: one version.

## Taste notes (not part of the brief)

- The "504 KING" sign is a nice touch, but the reference sign is a short amber block; a smaller, brighter amber sign would sit closer to the photo.
- The warm pink haze around the red signal is pleasant but larger than the reference's; tighten it once flakes are lit.

## Measurements

measure.py, render f0 vs reference (images resized to 960 px wide):

| Metric | Render | Reference |
|---|---|---|
| Tone mean | 0.300 | 0.262 |
| Tone p5 / median / p95 | 0.114 / 0.263 / 0.613 | 0.084 / 0.235 / 0.540 |
| Dynamic range | 0.689 | 0.704 |
| Near/far contrast ratio | 1.64 | 1.48 |
| Colorfulness | 0.116 | 0.128 |
| Tower region brightness / contrast | 0.315 / 0.112 | 0.324 / 0.086 |
| Road brightness / contrast / tile std | 0.357 / 0.158 / 0.057 | 0.357 / 0.179 / 0.094 |
| Road horizontal edge sharpness | 0.140 | 0.212 |
| Tram tile std / flat tiles | 0.076 / 5.3 % | 0.112 / 0.3 % |
| Right tower brightness / contrast / flat tiles | 0.238 / 0.155 / 6.9 % | 0.176 / 0.090 / 1.3 % |
| Left building brightness / flat tiles | 0.250 / 12.5 % | 0.175 / 6.9 % |
| Sky top median RGB | 44, 57, 100 | 42, 65, 96 |
| Road foreground p95 (0 to 255) | 204 | 122 |

Tower geometry, measured by hand on the crops (fractions of frame width W and height H):

| Metric | Render | Reference |
|---|---|---|
| Tip y | 0.03 | 0.02 |
| SkyPod y | 0.15 | 0.15 |
| Main pod y range | 0.264 to 0.294 | 0.25 to 0.33 |
| Main pod width | 0.036 W | 0.045 W |
| Shaft width under pod | 0.013 W | 0.018 W |
| Shaft width at roofline | 0.015 W | 0.031 W |
| Roofline where the tower emerges | 0.48 | 0.62 |
| Shaft brightness vs sky beside it | 0.55 to 0.60 vs 0.25 to 0.33 | about 0.30 vs 0.33, strip up to 0.6 |
| Pod peak brightness | 0.78 | 0.87 to 0.90 |

motion.py: sky region median displacement -2, +6 px per frame (190 px/s at 960 px width), direction down with 25 % sideways share; full frame -1, +2 px per frame; flicker max step 0.0001 (steady). The script's "in place" verdict is overridden by the visual track overlay (`judge_work/snow_tracks_sky.png`); loop seam not measured (no loop-end frame supplied).
