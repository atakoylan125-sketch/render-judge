# Round 2 report

## What was delivered

- `scene.glsl`: the bundled round 2 shader (one Shadertoy `mainImage`, WebGL2 / GLSL ES 3.00, no textures, no
  buffers). Source is `scene.src.glsl`, bundled with `glsl_tools.py bundle`; `glsl_tools.py check` reports 0 errors,
  0 warnings and the bundle compiles with glslangValidator.
- `frames/round2_f0.png` … `round2_f3.png`: 1920×1080 at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30, rendered from
  `scene.glsl` as delivered (AA = 2) in headless Chrome on WebGL2 (ANGLE Metal, Apple M2), about 0.74 s per frame.
- Loop check on this build: frames at t = 0 and t = 6 differ by at most 2/255 (the per-frame dither); t = 0 against
  t = 3 differs by up to 182/255, so the motion is real. `DEBUG_MODE` 2–6 all compile and render.
- Round 1 is kept as `render/scene_round1.src.glsl` and `render/scene_round1.glsl`.

## What I compared

I put the round 1 frames next to `reference.png` region by region (tower, streetcar, road, left corner, right tower,
sky, street depth). Round 1 read as CGI mainly because of: a tower that was a plain revolved profile, a grey slushy
road with little mirror, flat evenly lit facades with uniform windows, a boxy streetcar nose, an empty street, and a
clean noiseless image.

## What changed

**CN Tower (rebuilt).**
- Shaft is now the real cross-section: a hexagonal core with three tapering legs, instead of a round column.
- Main pod rebuilt in layers: soffit, white radome ring (334–346 m), deck levels (346–357 m) with a window band,
  domed roof and roof equipment. SkyPod at 447 m, antenna from 457 m to 553.3 m.
- Lighting: floodlit concrete legs that brighten toward the pod, lit elevator strip, glowing radome underside, deck
  windows, roof lamp ring, lit SkyPod band, white antenna with red band and red tip beacon, plus a soft bloom around
  the pod in the snowy air.
- Proportions kept at the real figures from the brief.

**Streetcar.**
- New nose: raked windshield plane with plan-rounded ends, new red/white/grey livery bands, headlights and marker
  lamps moved down to bumper height, driver silhouette in the cab.
- Interior rewritten: brighter ceiling light, seat backs, seated passengers, door leaves with yellow edges.
- Casts a shadow on the road and reflects in it.

**Road and ground.**
- Asphalt is now dark and wet with a mirror reflection whose roughness varies by puddle, plus stretched glow smears
  under every lamp, signal and headlight. The red signal now reflects on the road.
- Slush cover from warped noise, wet wheel tracks, ploughed ridges at the curbs, track bed and rails.
- Snow surfaces have lumpy normals; ground and streetcar receive a soft shadow from the nearest lamp.

**Buildings.**
- Glass towers: piers, floor slabs, pane-to-pane tone variation, recessed balconies, irregular lit rooms with
  per-room colour and brightness.
- Brick buildings: brick texture, recessed-looking window surrounds, sills carrying snow, warm rooms with varied
  curtains and brightness, shopfront with mullions on the left corner.
- Far blocks get their own sparse lit windows so the street has depth.

**Street life and props.** Two cars down the street with headlights and tail lights, pedestrians, a newspaper box,
construction hoarding, signs on the right pole.

**Overhead.** More span and feeder wires with sag, a crossarm on the pole, lattice rendering for the crane, snow
ridges kept on wires.

**Light, sky and camera.**
- Deeper blue sky with a warm glow near the horizon and a red tint around the signal.
- Halos rebalanced; red signal glow strengthened; lamp falloff and fog retuned so the street fades into haze.
- Film grain (seeded on the loop, so it also repeats every 6 s), vignette, mild saturation lift before the tonemap.

## Still different from the reference

- **Tower:** the shaft reads slimmer than in the photo and the pod a little smaller. I kept the real proportions
  rather than exaggerate them.
- **Streetcar:** the windshield is a fairly flat dark slab and the cab is boxier than the real Flexity nose.
- **Road:** more of a clean mirror than the photo; less slush texture and no curving tire marks. Rails run straight.
- **Facades** are material fields on flat boxes: windows are not modeled recesses and balconies have no railings.
  The right glass tower's panes look blocky.
- A pale lobby-door rectangle next to the right pole is brighter than anything at that spot in the photo.
- Trees are sparse line figures.
- It still reads as a render, not a photograph. The gap is mostly geometric detail and surface micro-variation.
- Not real time at 1080p with AA = 2 on this machine (about 1.4 fps). Motion speed is real time; frame rate is not.

## Tuning guide

Constants at the top of `scene.glsl`: `CAM_*` (framing), `EXPOSURE`, `SNOW_AMOUNT` / `SNOW_FALL` / `SNOW_SLANT` /
`SNOW_FOCUS` (snowfall), `FOG_DENSITY` / `FOG_FALLOFF` / `FOG_COLOR` (haze), `LAMP_POWER`, `WINDOW_GAIN`,
`WET_REFLECT`, `GLOW_GAIN`, `GRAIN`, `AA`. `CN_BASE` / `CN_YAW` place and turn the tower; `TRAM_C` places the
streetcar.
