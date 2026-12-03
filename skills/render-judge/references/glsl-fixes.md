# GLSL fixes for each realism cause

For fragment shaders (Shadertoy, WebGL2, GLSL ES 3.00). Function names below exist in the
GLSL library of [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills). If the
maker uses that library, name the function; otherwise describe the technique.

Every fix should say: what to change, which part of the scene, and what to look for in
the next render.

## 1. Light
- Soft shadows from the key light: `softShadow`. Look for penumbra that widens with distance from the contact point.
- Contact darkening: `calcAO` on every hit, multiplied into ambient and bounce only, not into direct light.
- Sky / environment fill instead of flat ambient: `hemisphereLight`, sky color from `simpleSky` or `atmosphereSky`.
- Bounce: add a cheap one-bounce term, e.g. the lamp color times albedo of the ground, onto nearby vertical faces, faded by distance.
- Light sources must light things: every emissive lamp also needs a point/spot light term with inverse-square falloff on nearby surfaces.
- Rim separation for hero objects: `rimLight`.

## 2. Materials
- Physically based shading: `shadePBR`, `specularGGX`, `distributionGGX`, `visibilitySmithGGX`, `fresnelSchlick`, `envBRDFApprox`.
- Roughness variation: drive roughness with `fbm` or `valueNoise` at two scales; wet areas lower, worn areas higher.
- Albedo variation per element: `hash12` / `hash13` on a cell id (brick, panel, window), small amplitude.
- Grime and streaks: vertical `fbm` stretched along y, stronger near the ground and under ledges.
- Glass: `fresnelDielectric`, dark base, reflections dominate at grazing angles.

## 3. Micro detail and edges
- Bevel every box: `sdRoundBox` / `opRound` instead of `sdBox`. Radius of a few cm in scene units.
- Panel lines and seams: `opEngrave`, `filteredStripes`, `filteredGrid` (filtered = no aliasing at distance).
- Break repetition: per-cell `hash` offsets, `domRepeatId` ids feeding variation.
- Detail falloff: `fbmLod` or fewer octaves with distance; use `projectedErrorPx` to decide.

## 4. Scale and proportion
- Model famous objects from official dimensions, scaled into scene units, then check the ratios in a render crop.
- Silhouette first: get the outline right in DEBUG mode (ids or normals) before any material.
- Use `sdCappedCone`, `sdRoundCone`, `opRevolve` for tapering towers; `sdHexPrism` for hexagonal columns.

## 5. Camera
- Focal length: `fovToFocal`; real lenses are 24 to 85 mm, not wide fisheye.
- Film response: `filmGrain`, `vignette`.
- Exposure: one constant, chosen so some areas fall to near-black and the brightest lights roll off.
- Bloom around bright points: in single pass, add an analytic glow per light source; true bloom needs a second buffer.
- Perspective: put the main subject on a diagonal, camera low or high, not parallel and centered.

## 6. Atmosphere and depth
- Distance fog: `distanceFog`; ground mist: `heightFog`. Fog color must follow the dominant light in that direction, not one constant.
- Aerial perspective: fog color cools and lightens with distance; contrast drops layer by layer.
- Volumes and light cones: `beerTransmittance`, `phaseHG`; keep step counts low.
- Never apply full fog to the hero object; cap its fog factor so its silhouette stays readable.

## 7. Color and tone
- Light in linear space, decode picked colors with `srgbToLinear`.
- Tonemap once per AA sample: `tonemapAgX` (or `tonemapACES`), then `linearToSrgb`, then `ditherTPDF`.
- Color separation: warm and cool sources stay distinct; blend colors in Oklab (`mixOklab`) to avoid muddy mixes.
- Saturation: real night scenes are mostly desaturated with a few saturated accents.

## 8. Motion and physics
- Falling particles: scroll the particle coordinate itself, p.y += fallSpeed * time, then take the cell id; do not animate only an offset inside a fixed cell. For a seamless loop of length L, choose fallSpeed so fallSpeed * L is a whole number of cells, and wrap ids with mod.
- Speed by depth: give each particle layer a virtual distance; screen speed and size scale with 1/distance.
- Depth test: compare each layer's virtual distance with the scene depth at that pixel, so particles pass behind near geometry.
- Visibility: keep a faint base visibility in dark areas and multiply by local light inside lamp and window cones; do not gate particles to zero outside light.
- Wind: one shared wind vector (slowly varying with time) drives rain angle, snow sway, smoke and flags.
- Ripples: rain rings on water/puddles appear at hashed positions, expand and fade over a short life tied to time.
- Steady light: derive any flicker from a deliberate source (neon, fire); never let global exposure depend on per-frame noise.
