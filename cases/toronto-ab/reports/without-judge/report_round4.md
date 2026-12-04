# Round 4 report

## What was delivered

- `scene.glsl`: the bundled round 4 shader (one Shadertoy `mainImage`, WebGL2 / GLSL ES 3.00, no textures, no
  buffers). Source is `scene.src.glsl`, bundled with `glsl_tools.py bundle`; `glsl_tools.py check` reports 0 errors,
  0 warnings and the bundle compiles with glslangValidator.
- `frames/round4_f0.png` … `round4_f3.png`: 1920×1080 at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30, rendered from
  `scene.glsl` as delivered.
- **Render time: 6.5–8.5 s per 1920×1080 frame** at 16 samples per pixel, in headless Chrome on WebGL2 (ANGLE Metal,
  Apple M2). The four delivered frames took 6.5, 6.5, 6.8 and 6.8 s; single test frames during the round took up to
  8.5 s. Round 3 took about 0.75 s at 2 samples.
- Loop check on this build: frames at t = 0 and t = 6 differ by at most 2/255 (the per-frame dither); t = 0 against
  t = 3 differs by up to 146/255. `DEBUG_MODE` 2–6 all compile and render.
- Round 3 is kept as `render/scene_round3.src.glsl` and `render/scene_round3.glsl`.

## What still gave round 3 away

Looking at `reference.png` as a photograph rather than as a layout:

1. **Edges and noise.** Round 3 was razor sharp with two samples per pixel; a real lens and sensor give soft edges.
2. **Faked blur.** Snow streaks were drawn shapes, the road's rough reflection was a fixed noise pattern, and shadow
   edges came from one ray. In the photo these are all true averages over the exposure.
3. **Streetcar surfaces.** Paint and glass reflected nothing but a sky tint, and the nose was a flat slab.
4. **Exposure.** The photo's street level is bright: lit snow, readable brick, glowing air around the lamps. Mine
   was dark with clean black air.
5. **Flat window openings** on the brick buildings, and too few lit rooms in the right tower.

## What changed

**Sampling (the main change).** 16 samples per pixel instead of 2, and each sample now differs in four ways:
- a Gaussian pixel offset (sigma 0.5 px), which gives lens-like softness instead of hard supersampled edges;
- its instant inside a 1/40 s shutter, so falling snow has real motion blur (the drawn streaks are gone);
- the tilt of the wet road's micro-surface, so reflections are a true glossy average rather than a noise pattern;
- the position on the street-lamp luminaire, so shadow edges have a penumbra.

The loop still closes exactly: sample times are offsets around the looped phase.

**Streetcar.**
- Paint and glass now get one traced mirror ray, including the lamps and signals that ray meets, plus a set of
  lit windows and a lamp behind the camera that exist only for these reflections.
- Nose reshaped: elliptical taper in plan and a larger roof-to-windshield blend, so the bumper now stands proud of
  the windshield instead of the front being one raked plane.

**Light and air.**
- Street lamps about 50 % stronger and ambient light about 50 % stronger, so snow, brick and the streetcar's white
  panels sit where the photo has them.
- Lamp halos are now the light scattered by the snowy air integrated along each view ray, instead of a fixed-size
  disc. I first set this too strong (it greyed the whole sky) and cut it by half with a distance falloff.
- Lower sky slightly lighter; oncoming headlights down the street brighter and closer.

**Buildings and ground.**
- Brick windows have a shadowed reveal at the head of each opening.
- Right glass tower: more lit units and brighter rooms.
- Grit showing through thin snow; the left sidewalk is more trodden and less of a clean white wedge.
- Slightly denser snowfall.

## Still different from the reference

- **It is closer but still not a photograph.** What remains is mostly modelling detail, not sampling.
- **Streetcar:** panels are still very clean and uniform, and the traced reflections are subtle because little lit
  scene sits behind the camera. The cab is rounder but still simpler than the real curved nose. The body is 22.5 m,
  not the real 30 m (kept from round 3 to match the photo's proportions).
- **Tower:** widths are still exaggerated by 1.32 to match the photo; heights are real.
- **Facades** are material fields on boxes: no modelled recesses, balcony fronts or rooftop clutter. The right
  tower is a regular grid, coarser than the photo.
- **Road:** foreground rails run straight where the photo's curve; slush is smoother than the photo.
- **No lens bloom or depth of field** beyond the pixel softness; highlights do not bleed as they do in the photo.
- **Trees** are sparse line figures.

## Tuning guide

Constants at the top of `scene.glsl`: `AA` (samples per pixel; render time scales with it), `SHUTTER` (snow motion
blur), `PIXEL_SOFT` (lens softness), `CAM_*` (framing), `EXPOSURE`, `SNOW_AMOUNT` / `SNOW_FALL` / `SNOW_SLANT` /
`SNOW_FOCUS` (snowfall), `FOG_DENSITY` / `FOG_FALLOFF` / `FOG_COLOR` (haze), `LAMP_POWER`, `WINDOW_GAIN`,
`WET_REFLECT`, `GLOW_GAIN`, `GRAIN`. `TRAM_C` / `TRAM_AX` / `TRAM_ZS` place, turn and shorten the streetcar;
`CN_BASE` / `CN_YAW` / `CN_FAT` place, turn and widen the tower.
