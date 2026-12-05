# Physics checklist: does the world move and behave like the real one?

A still frame can hide most physics failures. Snow that jitters in place, light that
flickers, a loop that jumps: none of these show in one frame. Judge motion from at least
3 frames at known times (or a short clip), and run `scripts/motion.py` on them.

For each rule: write where you looked and what you saw, then the verdict `PASS`, `FAIL` or
`UNREADABLE` (with what would settle it). Fixes are written in Stage 3.

Numbers below are real-world values. Convert them to pixels with the scene scale
(`--px-per-m`, estimated from an object of known size: a door is about 2 m, a car about
4.5 m long, a storey about 3 m).

## 1. Gravity and falling things

| Rule | Real value | What breaks it in agent-built scenes |
|---|---|---|
| Precipitation falls down, continuously, across the whole frame | Rain about 6-9 m/s; snow about 0.5-1.5 m/s; drizzle about 2 m/s | Particles jitter or blink inside fixed cells instead of travelling; only the coordinate inside the cell moves |
| Fall speed is far larger than sideways sway (except light snow in wind) | Rain streaks lean a few degrees in wind; snow sways but still descends | Horizontal sway as large as the fall, so flakes look like floating dust |
| Near particles move faster on screen than far ones | Screen speed scales with 1/distance | All layers drift at the same screen speed: a 2D overlay |
| Rain streak length matches speed and shutter | At 1/50 s, a 6 m/s drop leaves a 12 cm streak | Streaks the same length at every depth, or round dots for rain |
| Particles pass behind near objects and in front of far ones | Depth-tested | Particles drawn on top of everything |

Measure: `motion.py` gives the dominant motion direction and screen speed of bright
particles; compare the vertical speed with the expected value at the layer's distance.

## 2. Wind

| Rule | What breaks it |
|---|---|
| Rain, snow, smoke, steam, flags and trees all lean the same way | Each system has its own direction |
| Gusts vary slowly over seconds, not per frame | Direction jumps frame to frame |

## 3. Light

| Rule | What breaks it |
|---|---|
| A light source lights the surfaces near it, with falloff about 1/distance^2 | Lamps glow in the air but the wall beside them stays dark |
| Shadows fall away from the light, and objects shadow each other | No cast shadows, or shadows pointing the wrong way |
| Contact points are darker (ambient occlusion) | Objects float on the ground |
| Light is steady unless the source flickers for a reason | Global brightness pulses frame to frame |
| Particles brighten inside light cones and fade outside them | Particles equally bright everywhere, or invisible everywhere dark |

Measure: `motion.py` reports frame-to-frame mean brightness change (flicker).

## 4. Reflections and water

| Rule | What breaks it |
|---|---|
| Reflections get stronger at grazing angles (Fresnel) | Same reflection strength at every angle |
| A reflection sits vertically below its source, stretched on rough or rippled water | Reflections at the wrong x position, or a source with no reflection |
| Rain on water makes expanding rings that appear and fade | Static ring pattern, or rings that do not move |
| Wet surfaces darken and gain contrast; dry patches stay matte | The whole ground equally mirror-like |

## 5. Camera, parallax and depth

| Rule | What breaks it |
|---|---|
| When the camera moves, near objects shift more than far ones | Whole scene slides as one picture |
| A long lens from far away flattens depth; real depth needs something near the camera | Long telephoto, eye-level camera, nothing within the first 50 m: the scene reads as cardboard cut-outs |
| Objects show more than one face unless seen straight on | Axis-aligned boxes facing the camera |
| Atmosphere: far objects lose contrast and shift toward the fog color | Far objects as crisp as near ones |

Fix order for flat scenes: move or raise the camera, shorten the lens, add a foreground
anchor (railing, pier, tree, wall edge), then rotate buildings so two faces show. Materials
come after.

## 6. Time and loops

| Rule | What breaks it |
|---|---|
| A looping clip has no visible jump between the last and first frame | Seam: particles or ripples snap back |
| Motion speed is the same in every loop | Speed tied to frame count instead of time |

Measure: `motion.py --loop` compares the last frame with the first.

## Reporting

List each rule you checked in the plausibility table: where, seen (frame numbers, region,
measured value vs expected), verdict. Physics failures a viewer notices within two seconds
of playback go near the top of the fixes.
