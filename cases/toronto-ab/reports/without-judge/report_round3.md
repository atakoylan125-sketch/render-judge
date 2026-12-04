# Round 3 report

## What was delivered

- `scene.glsl`: the bundled round 3 shader (one Shadertoy `mainImage`, WebGL2 / GLSL ES 3.00, no textures, no
  buffers). Source is `scene.src.glsl`, bundled with `glsl_tools.py bundle`; `glsl_tools.py check` reports 0 errors,
  0 warnings and the bundle compiles with glslangValidator.
- `frames/round3_f0.png` … `round3_f3.png`: 1920×1080 at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30, rendered from
  `scene.glsl` as delivered (AA = 2) in headless Chrome on WebGL2 (ANGLE Metal, Apple M2), about 0.75 s per frame.
- Loop check on this build: frames at t = 0 and t = 6 differ by at most 2/255 (the per-frame dither); t = 0 against
  t = 3 differs by up to 158/255. `DEBUG_MODE` 2–6 all compile and render.
- Round 2 is kept as `render/scene_round2.src.glsl` and `render/scene_round2.glsl`.

## Which round 2 fixes landed, and what still read as a render

Landed: the wet dark road with light smears, the layered tower with its lit strip, the lit streetcar interior with
passengers, cars and props down the street, grain and vignette.

Still wrong in round 2, measured against `reference.png`:

1. **Streetcar pose and size.** In the photo the car spans 35–83 % of the frame width and its lines vanish well left
   of the street's vanishing point: it stands about 13° off the street axis and is shorter and taller on screen than
   mine was (40–79 %, parallel to the street).
2. **Tower.** The pod in the photo is far heavier than mine: a bright white ring under a wider dark deck with a row
   of lamps on top, on a thicker shaft.
3. **Track bed.** The photo's streetcar stands on a white snow band with thin dark rails. Mine stood on wet mirror.
4. **Road.** A clean mirror image of the streetcar, where the photo shows broken, grainy vertical streaks.
5. **Snow.** Uniform crisp round dots; the photo has soft, slightly streaked flakes of uneven brightness.
6. **Right glass tower.** Too dark, with large high-contrast blocks.
7. **Colour.** Sky too saturated; a wide magenta wash around the red signal; low-building windows too large and
   too yellow.

## What changed

**Streetcar (re-posed and reworked).**
- Rotated 12.9° off the street axis and moved to match the photo's footprint; it now spans about 34–84 % of the
  frame width. The body is modelled at 22.5 m rather than 30 m, because that is the length-to-height ratio the photo
  shows. The curb-side track, the rails, both contact wires, the hangers, the pantograph, the headlight beams and
  the interior light spill all follow the new heading; the track swings back parallel to the street behind the car.
- Fewer, larger windows (three per section, as in the photo), wider doors, brighter interior, wider white swoosh at
  the cab, steeper windshield rake and a rounder nose in plan.
- Roof is red under patchy snow instead of grey. The lit saloon is visible through the windshield.
- Road spray greys and dulls the skirt; glass now gets a tight lamp highlight and paint a broad one (this removed
  the grey veil on the cab glass). A soft glow of the lit saloon hangs in the snowy air.

**CN Tower.**
- Pod re-layered to read like the photo: bright white radome ring (336–343 m), wider dark window decks above it
  (343–357 m) with a lit lower row, and a ring of lamps on the roof edge that still chases around on the loop.
- Whole tower widened radially by 1.32 so the shaft and pod carry the weight they have in the photo. **All heights
  are unchanged** (553 m, pod 336–357 m, SkyPod 447 m, antenna from 457 m); only the widths are exaggerated.
- Brighter floodlit shaft, wider elevator light strip, brighter lower antenna, larger bloom around the pod.

**Ground.**
- The track bed now keeps its snow, with thin melted grooves at the rails, and lit snow is brighter.
- Shadow on the bed in front of the car now comes from the lamp on the viewer's side, so that snow is lit as in the
  photo instead of sitting in the car's shadow.
- The wet road's reflection is broken up by a grainy smear toward the viewer, strongest on damp asphalt and weakest
  in puddles, so reflections read as streaks rather than a mirror image.
- Curved tyre arcs through the intersection in the left foreground.

**Snowfall.** Flakes are short motion-blurred streaks of varied length, with soft edges, uneven brightness and a
wider size spread.

**Buildings.**
- Glass towers rewritten: lighter glazing that reflects the overcast sky unevenly, thinner slab edges, transom bars,
  a bright top line on the balcony railings, more lit units in mostly warm white with blinds or furniture in some.
- Low building on the right: windows dimmer and cooler; the pale lobby door from round 2 toned down.
- Crane lightened so its lattice shows against the sky.

**Light and colour.**
- Six-point aperture stars on the two brightest street lamps and a headlight.
- Smaller halo around the red signals (removes the magenta wash in the sky).
- Sky less saturated; overall saturation lift cut from 1.22 to 1.08; exposure up from 1.15 to 1.25.

## Still different from the reference

- **It still reads as a render.** Surfaces are too clean and flat: facades are material fields on boxes, the
  streetcar's panels have no reflections of the street, and there is no real depth of field or lens bloom.
- **Tower:** widths are exaggerated by 1.32 to match the photo, so radial proportions are no longer real. The roof
  dome above the decks is hidden from this angle; the photo shows one.
- **Streetcar:** the cab is still a raked slab rather than the real curved nose, and the windshield is a plain
  grey-lit pane. The body is 22.5 m, not the real 30 m.
- **Right glass tower:** a regular grid; the photo has finer floors, glass balcony fronts and far more lit detail.
- **Road:** rails in the foreground run straight where the photo's curve to the lower right; slush texture is still
  smoother than the photo.
- **Street lamp behind the streetcar** sits higher and further left than the photo's.
- **Trees** are sparse line figures.
- Not real time at 1080p with AA = 2 on this machine (about 1.3 fps). Motion speed is real time; frame rate is not.

## Tuning guide

Constants at the top of `scene.glsl`: `CAM_*` (framing), `EXPOSURE`, `SNOW_AMOUNT` / `SNOW_FALL` / `SNOW_SLANT` /
`SNOW_FOCUS` (snowfall), `FOG_DENSITY` / `FOG_FALLOFF` / `FOG_COLOR` (haze), `LAMP_POWER`, `WINDOW_GAIN`,
`WET_REFLECT`, `GLOW_GAIN`, `GRAIN`, `AA`. `TRAM_C` / `TRAM_AX` / `TRAM_ZS` place, turn and shorten the streetcar;
`CN_BASE` / `CN_YAW` / `CN_FAT` place, turn and widen the tower (`CN_FAT = 1.0` restores real widths).
