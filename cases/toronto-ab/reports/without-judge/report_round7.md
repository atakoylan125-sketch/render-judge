# Round 7 report

## What was delivered

- `scene.glsl`: round 6 plus materials adapted from glsl-studies (one Shadertoy `mainImage`, no textures, no buffers).
  `glsl_tools.py check` reports 0 errors, 0 warnings and the bundle compiles with glslangValidator. A credit comment
  at the top names each study used.
- `frames/round7_f0.png`: 1920×1080 at iTime 2.0, 16 samples per pixel (same as round 6).
- `frames/round6_vs_round7.png`: round 6 on the left, round 7 on the right (3840×1080).
- **Render time: 10.4 s** for the 1080p still (round 6: 8.0 s), headless Chrome, WebGL2, ANGLE Metal, Apple M2.
- glsl-studies is cloned at `../glsl-studies` (next to this project, `git clone --depth 1`).
- Round 6 is kept as `render/scene_round6.src.glsl` and `render/scene_round6.glsl`. No video was rendered.

Camera, composition, streetcar, signal timing, motion, fog, snow and all heights are unchanged.

## Studies used and what was adapted

| Study | Where | What was adapted |
| --- | --- | --- |
| `urban/lib/04_wet_asphalt_puddle_and_oil_slick` | road | Dry / damp-collar / pooled zones from height above a water line; the study's wet-darkening law; its two-size crushed-aggregate cells and stone palette; the six-wavelength Airy thin-film reflectance, used as a tint on the mirror reflection of a few puddles. |
| `urban/lib/01_asphalt_aggregate_and_tar_crack` | road, less wet patches | The jagged multi-frequency crack centre line and the poured-tar bead profile: two sealed cracks along the lanes and one across about every 11 m. Tar is darker and more mirror-like than the asphalt around it. |
| `urban/lib/06_exposed_aggregate_sidewalk_slab` | sidewalks | 1.5 m slabs with V-groove joints, a troweled border around an exposed-aggregate panel, one layer of the study's rounded river pebbles with its six stone species, and a smooth curb stone. |
| `construction/lib/08_flemish_brick_bond` | both brick buildings | True Flemish bond at 215 × 102.5 × 65 mm with 10 mm joints (75 mm courses, headers centred over stretchers); the study's clay, dark-header and lime-mortar colours; firing blotches and drag marks; a shadow in each raked bed joint. Each wall keeps its own base colour. |
| `construction/lib/15_glass_curtain_wall` | both glass towers | Slightly bowed panes that each mirror a night skyline (the study's bearing-based tower rings, darkened for night); view-angle Fresnel; the ray continued one metre behind the pane so lit rooms get depth, a ceiling and a strip light; an opaque spandrel band above each slab; a bright lip on the mullion caps. |
| `ice/lib/03_clear_glaze_around_a_wire` | overhead wires | A clear ice jacket that hangs thicker below the wire with drip lobes, shows the background through it, mirrors the sky at its rim and catches the street lamps on its upper flank. |

All were rewritten as functions in metres with `iResolution` / `iTime`-derived values; none of the studies' cameras,
studio lighting, SDF blocks or tonemappers was taken.

## Studies skipped

- `volumes/lib/17_embedded_lantern` and `volumes/lib/18_mist_against_backdrop`: not used. Both are scene presets for
  the collection's ray-marched single-scattering renderer (64 view samples and 12 light samples per pixel in a
  2-unit box). My lamp halos are a closed-form integral of the same single scattering in uniform fog, at no march
  cost, for about 40 lights. Marching would cost far more and would change the round 6 fog, which had to stay.

## What is and is not visible in this frame

- **Visible:** the brick bond with its darker headers on the left corner building; lighter, warm sidewalk slabs with
  joints where the snow is trodden away; per-pane variation and a cooler, more mirror-like face on the glass towers;
  thin ice and small icicles under the nearer wires; crisper puddle shorelines.
- **Below one pixel from this camera:** the nearest ground is about 10 m away at a grazing angle, so the asphalt
  aggregate (11 mm stones) and the sidewalk pebbles (18–28 mm) are filtered to their average colour. The code is in
  the shader and resolves within about 3–4 m.
- **Hard to see:** the tar-sealed cracks and the oil-film tint are in the shader but I could not pick them out with
  confidence in the still; most of the road is under snow or dark water, and at this grazing angle the film's
  colour contrast is physically weak.
- **Changed look:** the glass towers read bluer and slightly brighter than in round 6, because glazing now mirrors
  the sky instead of being lit as a matte surface.

## Not checked

- `DEBUG_MODE` 2–6 compile through the checker's variants but were not rendered this round.
- Temporal stability (shimmer) was only addressed by distance filtering; no video was rendered to confirm it.
