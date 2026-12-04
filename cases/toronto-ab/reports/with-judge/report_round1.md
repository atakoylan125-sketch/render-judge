# Round 1 report

## Deliverables

- `scene.glsl`: bundled, paste-ready Shadertoy shader (`mainImage` only, no textures, no custom uniforms).
- `frames/round1_f0.png` … `round1_f3.png`: 1920x1080 at iTime = 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30.
- `src/scene_src.glsl`: the unbundled source written against the skill library (kept for later rounds).

## How it was built (skill workflow)

1. **Target**: taken from `reference.png` and the brief. I measured landmark positions in the reference and fitted a camera to them.
2. **Route**: the GLSL Studies catalog has no whole street scene (only material studies such as wet asphalt and brick bond), so I started from the bundled `procedural-city.glsl` template and `procedural-buildings.md`: SDF massing with filtered facade fields.
3. **Library**: all building blocks are called by name and inlined by the bundler (`raymarch`, `calcNormal`, `calcAO`, `sdBox`/`sdRoundBox`/`sdCapsule`, `smin`/`smax`, `domRepeat`, `facadeWindowMask`, `filteredGrid`, `fbm`/`fbmLod`/`gradientNoiseD`/`valueNoise`, PCG hashes, `cameraMatrix`/`cameraRay`, `specularGGX`, `envBRDFApprox`, `hemisphereLight`, `heightFog`, `tonemapAgX`, `linearToSrgb`, `ditherTPDF`, `aaOffset`, `vignette`, debug views).
4. **Bundle and check**: `glsl_tools.py bundle` then `glsl_tools.py check`: compiled with glslangValidator, 0 errors, 0 warnings. It also compiles and runs in WebGL2 (headless Chrome, ANGLE/Metal), which is how the frames were rendered.

## What is in the scene

- **Camera**: street level on the sidewalk corner, about a 35 mm lens, turned right of the street axis with a slight upward tilt.
- **Streetcar**: SDF model, three sections with two dark articulation bellows, raked rounded nose, red/white livery bands, roof equipment with a snow dusting, pantograph touching the contact wire. Lit saloon windows show an interior (far wall, ceiling light strips, yellow grab poles, seated passenger silhouettes), doors, amber side signs, a dot-matrix front destination sign ("504 KING"), headlights and marker lamps. It does not move.
- **Overhead**: 24 analytic wire segments (two contact wires, cross spans, diagonal pull-offs and feeders, pole-to-pole lines) plus droppers and insulators, each with a lumpy snow ridge on top.
- **Left**: brick corner building with warm shop windows, lit upper windows, cornice; dark balconied tower behind it; utility pole with mast arm and a red signal, second red signal on the pole; street lamps and bare trees receding.
- **Mid-ground**: street walls with shopfronts, lamps, red signals and car lights fading into haze.
- **Right**: dark glass tower with balcony slabs and irregular warm rooms, low brick building with a lit shopfront, brick mid-rise, bare concrete construction frame, tower crane with a red tip light.
- **CN Tower**: analytic silhouette with the brief's real heights (553 m total, main pod 335–357 m, SkyPod 442–452 m, antenna from 457 m), about 890 m away, left of centre, pod floodlit, antenna beacon.
- **Ground**: wet asphalt with wheel paths and slush, snow on the track bed with rails showing, ploughed banks along the curbs, snowy sidewalks. One mirror ray gives the streetcar and signal reflections; point lights add stretched streaks (the red signal glow on the road).
- **Sky and air**: deep blue sky, warm glow near the horizon, height-dependent snow haze, halos around lamps.
- **Snowfall**: 13 depth layers, depth-tested against the scene, lit by nearby lamps, slightly defocused when close.

## Timing

- All motion enters through `mod(iTime, 6.0)`. Each snow layer falls an integer number of cells per 6 s, and flake sway and the tower beacon use integer cycle counts.
- Checked: renders at iTime = 0 and iTime = 6 are byte-identical; iTime = 3 differs.
- Fall speed is about 1.25 m/s in scene units (real time). Between the four delivered frames only the flakes change.

## Known gaps against the reference

- The reference perspective is not self-consistent (the streetcar and the street vanish to different points), so the camera is a compromise. Landmarks sit within a few percent of frame width; the low brick building's roofline slopes down to the left where the reference keeps it nearly level.
- The streetcar nose is simpler than the real Flexity cab (no curved white swoosh, plain windshield).
- Windows, brick courses, sills and balcony guards are material fields on flat walls, not modelled recesses. Snow cover is a mask driven by surface orientation and noise, not accumulation.
- The construction site has no scaffolding detail; the crane is solid members, not a lattice.
- Trees are a few capsules each; the far cars are light sprites only.
- No true bloom or depth of field (single pass): glows are analytic sprites.
- Wires are thinner and their snow lumps smaller than in the reference.

## Tuning

Named constants at the top of the shader: `AA`, `EXPOSURE`, `CAM_*`, `SNOW_AMOUNT`, `SNOW_FALL_SPEED`, `SNOW_WIND`, `SNOW_SHUTTER`, `HAZE_DENSITY`, `HAZE_FALLOFF`, `ROAD_WETNESS`, `GLOW_GAIN`, `WINDOW_GAIN`, `TRAM_LIGHT_GAIN`. `DEBUG_MODE`: 2 normals, 3 material ids, 4 march steps, 5 wet/snow masks, 6 lighting only. I rendered modes 3 and 5 during the build to check the massing and the road masks. Frames use `AA = 2`.
