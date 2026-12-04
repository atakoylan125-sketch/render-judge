# Round 2 report

## Deliverables

- `scene.glsl`: bundled Shadertoy shader (`mainImage` only), rebuilt from `src/scene_src.glsl`.
- `frames/round2_f0.png` … `round2_f3.png`: 1920x1080 at iTime = 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30.
- `judge_round1.md`: the independent judge's report on round 1 (written by a separate subagent that did not see the shader source; its scratch files are in `judge_work/`).

## Judge verdict on round 1

REWORK. Composition matched, but the frame read as a stylised low-poly render. Findings in its order of severity: flat ambient lighting, CN Tower not matching the reference, mirror-like road, flat-shaded streetcar, identical hard-edged snowflakes, blank facades, little settled snow, no camera response, weak mid-ground props.

## What changed, by judge finding

1. **Lighting.** Found and fixed a bug: the street-lamp cone test was inverted, so lamps lit nothing below them. Ambient is cut to about a third. Lamps are warmer. The two off-screen lamps now sit over the near corner and across from the streetcar, so they light the corner snow and the streetcar side. Streetcar window spill on the ground is warmer.
2. **CN Tower (rebuilt).** It is now a sphere-traced solid of revolution instead of a flat silhouette, so the pod is seen from below.
   - Shaft: three-winged, tapering with a base flare, dark concrete with a cool LED strip up the camera-facing recess.
   - Main pod: white floodlit radome ring with a shaded underside and blue inner rim, dark glazed decks with small lights, roof with a ring of warm bulbs, equipment cluster.
   - SkyPod lit from below; antenna with a lit lower section, red bands and a red tip that blinks on a 3 s period (loops in 6 s).
   - The building that hid the lower shaft is lowered, so the tower now emerges at the roofline as in the reference.
   - Liberty taken: the pod is 14 % wider and its body stretched from 343–372 m to 343–380 m to match the heavier pod in the reference. Tip (553 m), SkyPod (447 m), antenna base (457 m) and pod base (336 m) keep the real heights.
3. **Road.** The reflection normal is now broken by rut and grain noise, mirror strength is lower and patchy, and light streaks are broken by the same mask. Asphalt is darker. Snow now covers the track bed and reaches into the near lanes with a noisy edge. Curb banks are larger and lumpy, with a pile at the corner.
4. **Streetcar.** More upright nose. New livery: red skirt, white band, black window band, white band, red roof, and a white arc sweeping up around the cab. Taller windows and door glass. Lit cab with a driver silhouette behind the windshield. Warmer interior with seat rows and fewer riders.
5. **Snowflakes.** Soft round sprites with continuous sizes, 16 depth layers (was 13) with many more fine far flakes, larger faint out-of-focus near flakes, stronger lighting from nearby lamps.
6. **Facades.** Right tower storeys read at about half the previous size; fewer, dimmer, more varied lit rooms; darker glass and frames. Left brick is darker; its shop window and upper window are dimmer and more amber.
7. **Settled snow.** Wire snow is now broken clumps instead of a uniform stripe; wires are slightly thicker.
8. **Camera and colour.** Film grain (indexed by looped time), exposure down from 1.15 to 1.08, sky shifted from violet to slate blue.

## Measurements against the reference (mean RGB, 960 px wide)

| Region | Reference | Round 2 |
|---|---|---|
| Whole frame | 68, 66, 73 | 70, 66, 77 |
| Sky top | 40, 60, 89 | 38, 55, 86 |
| Sky near horizon | 100, 87, 103 | 106, 89, 104 |
| Left brick building | 47, 33, 27 | 55, 36, 38 |
| Right tower | 42, 44, 47 | 32, 33, 42 |
| Road | 102, 83, 78 | 111, 100, 96 |
| Snow, lower right | 109, 93, 89 | 138, 131, 127 |
| Streetcar | 100, 78, 72 | 118, 95, 97 |

## Checks

- `glsl_tools.py bundle` + `check`: 0 errors, 0 warnings.
- Loop: renders at iTime 0 and 6 are byte-identical. Frames at 5.9667 and 6 differ by the same amount as two consecutive delivered frames (about 4.4 % of pixels), so there is no jump at the seam.
- Between f0 and f3 about 4.4 % of pixels change (flakes and grain); nothing in the streetcar depends on time.

## Not fixed, or only partly

The frame is closer to the reference but still reads as a render, not a photo.

- Passengers are still simple silhouettes, and some stand in the door glass.
- Windows are still material fields on flat walls: no recesses, no room interiors; the left shopfront is a plain lit panel.
- Ground snow is brighter and cooler than the reference; curb banks look smooth.
- The tower's upper shaft (between pod and SkyPod) is still lighter than in the reference.
- No snow on sills, cornices, signal heads or the low building's roof edge beyond the existing orientation mask.
- Crane is still solid members, trees are still a few capsules, far cars are lights without bodies.
- Lamps have halos and two have star sprites, but there is no true bloom.
- Point lights cast no shadows.
- The round 2 frames have not been through the judge yet.
