# Round 3 report

## Deliverables

- `scene.glsl`: bundled Shadertoy shader (`mainImage` only), rebuilt from `src/scene_src.glsl`.
- `frames/round3_f0.png` … `round3_f3.png`: 1920x1080 at iTime = 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30.
- `frames/loop_check/round3_t0.png`, `round3_t5.9667.png`, `round3_t6.png`: extra frames the judge asked for, so the 6 s loop can be checked from pixels.
- `judge_round2.md`: the independent judge's report on round 2 (separate subagent, no access to the shader source; scratch files in `judge_work/round2/`).

## Judge verdict on round 2

REWORK against the "hard to tell apart from the photo" goal: much closer than round 1, CN Tower now recognisable at a glance, but still identified as a render within a second. Its ranked render-tells: matte faceted streetcar, blank building slabs with identical window cards, lamps that do not light the air, wax-like snow and glittery asphalt, pod mismatches on the tower, bokeh-ball flakes, primitive street furniture, camera finish.

## What changed, by judge finding

1. **Streetcar.**
   - Rounder body section and a smoother nose blend; lower, rounded roof housings.
   - Clear-coat paint: roughness 0.13 with full specular from every lamp, deeper red, neutral white.
   - Dirty spray along the skirt, patchy snow cap on the roof.
   - Passengers have hashed head size, shoulder width, lean and some hats; none are drawn inside the door glass.
   - Windshield is darker with a dimmer cab behind it.
2. **Buildings.**
   - Lit windows are now interior-mapped rooms (back wall with door and picture, ceiling, floor, side walls, lamp hot spot, blinds, curtains, a few cool rooms), so they show depth and parallax. Applied to the left corner building, its shopfront and the right tower.
   - Right tower: each dark pane reflects a different amount of sky, slab edges are paler, lit rooms cluster irregularly.
   - Low building behind the streetcar: snow line on the parapet, cool-white glazed entrance.
3. **Lamps and air.**
   - Street lamps are about 1.7 times stronger, so they leave pools on snow and walls.
   - Each lamp has a soft cone of lit snow below it and a tighter core; star rays on the two nearest lamps and the headlights, weaker ones on the next two.
   - Flakes are lit by nearby lamps about twice as strongly, with a downward cone for street lamps and a lower base level.
   - Streetcar window spill on the snow now follows the window and pillar rhythm.
4. **Ground.**
   - Snow has a two-scale bump so banks no longer shade as smooth wax; snow is neutral rather than beige and dirtied along the road edges.
   - Asphalt is darker; the reflection break-up is stretched along the view direction and the white speckle is roughly halved.
5. **CN Tower.**
   - Radome is a rounder torus and the glazed decks now overhang it; the roof is a low dome.
   - Roof lights are round warm points instead of square tabs.
   - Radome is blue-white; the upper shaft is lit blue from the pod.
   - Light strip is narrower, dimmer and graded brighter toward the base; the antenna is dimmer and fades toward the tip.
   - Base flare is wider.
   - Not done: the judge asked to move the pod about 0.025 of frame height lower. I kept the pod base at the brief's 336 m instead.
6. **Snowflakes.** Smaller size distribution with far fewer mid-size discs, large near flakes at half the opacity, a short smear along the fall direction.
7. **Wires and props.** Wire snow is a thin continuous dusting with occasional clumps instead of dashes. Crane has a pale lattice pattern as a material (not see-through). Trees have crooked, bent branches.
8. **Camera finish.** Grain down from 0.035 to 0.026; sky raised about 10 %.

## Measurements against the reference (mean RGB, 960 px wide)

| Region | Reference | Round 2 | Round 3 |
|---|---|---|---|
| Whole frame | 68, 66, 73 | 70, 66, 77 | 74, 71, 81 |
| Sky top | 40, 60, 89 | 38, 55, 86 | 44, 62, 92 |
| Sky near horizon | 100, 87, 103 | 106, 89, 104 | 112, 96, 110 |
| Left brick building | 47, 33, 27 | 55, 36, 38 | 56, 38, 39 |
| Right tower | 42, 44, 47 | 32, 33, 42 | 43, 44, 52 |
| Road | 102, 83, 78 | 111, 100, 96 | 108, 97, 94 |
| Snow, lower right | 109, 93, 89 | 138, 131, 127 | 132, 126, 123 |
| Streetcar | 100, 78, 72 | 118, 95, 97 | 115, 98, 101 |

The frame as a whole is now slightly brighter than the reference (the stronger lamps and raised sky), and the ground is still cooler than the reference's warm cast.

## Checks

- `glsl_tools.py bundle` + `check`: 0 errors, 0 warnings.
- Loop: frames at iTime 0 and 6 are byte-identical. Pixels differing by more than 30/255: 0.32 % between f0 and f1, 0.30 % between iTime 5.9667 and 6, so the seam steps like any other frame pair.
- Nothing in the streetcar depends on time.

## Not fixed, or only partly

The frame still reads as a render.

- A flat red plate shows on the ground under the streetcar nose; I did not track down its cause.
- The streetcar interior is still a bright, simple backdrop with silhouette passengers; the windshield still reads as a flat grey panel.
- Right-tower and far-street windows are still mostly similar amber; the far shopfront row is still a strip of panels.
- No cast shadows from lamps, poles or the streetcar.
- No curved tire tracks at the corner; the red road reflection is still several bars.
- No snow caps on signal heads, sills or pole tops; no hanger fittings, sign plates, bin, cars or pedestrians.
- The crane is not a see-through lattice; tree edges are not specially antialiased.
- No distance-based softening of far geometry.
- The round 3 frames have not been through the judge.
