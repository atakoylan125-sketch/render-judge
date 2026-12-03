# Realism diagnosis: why a render looks fake

Go through all eight causes for every image. Mark each one: `clear`, `present`, `severe`.
For each `present` or `severe`, name where in the frame and what you see.
These apply to any generated visual: shader, 3D render, AI image, video frame.

## 1. Light

The single most common cause of the clay look.

| Symptom | What it means |
|---|---|
| Every surface lit to the same level; no area falls into real shadow | One light plus a flat ambient term |
| Shadows with knife-sharp edges everywhere, or no shadows at all | No area lights, no soft shadow |
| Corners and contact points as bright as open faces | No ambient occlusion |
| No color picked up from neighbors (warm lamp does not warm the wall next to it) | No bounce light |
| Light sources glow but light nothing around them | Emission painted on, not light cast |

Measure: tone spread (`dynamic_range`, `pct_flat_tiles`); contact regions vs open regions.

## 2. Materials

| Symptom | What it means |
|---|---|
| A whole object one flat color | No albedo variation |
| Every surface equally shiny or equally matte | One roughness value per material |
| Reflections identical across a surface | No roughness map, no wear |
| Paint, metal, glass, concrete all respond to light the same way | Missing material model (no Fresnel, no metal/dielectric split) |
| Brand new, spotless everything | No dirt, streaks, grime where water and hands would leave it |

## 3. Micro detail and edges

| Symptom | What it means |
|---|---|
| Edges perfectly sharp, catching no highlight | No bevels; real objects have rounded edges that catch light |
| Large surfaces smooth as plastic up close | No small-scale noise, seams, panel lines |
| Repetition you can spot (same window, same brick) | Tiling without variation |

Measure: `detail.laplacian_var`, `detail.pct_flat_tiles` per region.

## 4. Scale and proportion

| Symptom | What it means |
|---|---|
| A famous object that does not look like itself | Proportions invented instead of measured |
| People, doors, windows wrong size relative to each other | No shared scale |
| Distant objects with as much detail as near ones | Detail does not fall off with distance |

Fix by measuring the real object (official dimensions, reference photo) and checking
ratios in the render.

## 5. Camera

| Symptom | What it means |
|---|---|
| Perfect focus everywhere, perfect geometry, no grain | Ideal virtual camera, not a real lens |
| Subject parallel to the frame, centered, eye level | Composition with no perspective depth |
| Exposure set so nothing is dark or bright | No exposure decision |

Real cameras add: slight vignette, grain, depth of field, lens bloom around bright points,
a chosen exposure that lets some areas fall to black.

**The flat-depth trap.** A long telephoto from far away, at eye level, with nothing near the
camera, compresses everything into cut-out layers. No material or lighting fix rescues it.
Check camera distance, height and focal length first. Fix by raising or moving the camera,
shortening the lens, and adding a foreground anchor within the first tens of metres.

## 6. Atmosphere and depth

| Symptom | What it means |
|---|---|
| Far objects as sharp and contrasty as near ones | No aerial perspective |
| One uniform haze color over the whole frame | Fog not tied to distance or light |
| Fog that hides the subject instead of separating layers | Fog density wrong, or applied to the hero object |

Measure: `depth.near_over_far_contrast` (should be clearly above 1 for outdoor depth),
`depth.blue_over_red_far` vs near (far usually cooler at night and by day).

## 7. Color and tone

| Symptom | What it means |
|---|---|
| Colors fully saturated and pure (pure red, pure white) | No tonemapping or grading |
| Highlights clipped or, the opposite, nothing reaches bright | Exposure and tone curve wrong |
| Banding in dark gradients | No dithering |
| Warm and cool sources all drift to one tint | No color separation between light sources |

Measure: `tone.pct_clipped`, `tone.pct_near_black`, `colorfulness`.

## 8. Motion and physics

Anything that moves must move like the real thing: precipitation falls and travels, wind is
shared, light is steady, loops do not jump, near things shift more than far things.
Use `references/physics-checklist.md` and `scripts/motion.py`. A still frame can look
right while the clip is wrong; never mark this cause `clear` from one frame.

## Severity guide

- `severe`: a viewer notices it in the first second; it alone makes the image read as fake.
- `present`: noticeable on a second look.
- `clear`: no issue found.

Fix `severe` items first, in the order 5 (camera), 8 (motion), 1, 4, 6, 2, 3, 7. Light and proportion carry more
realism than detail; adding micro detail to a badly lit scene makes it look like a detailed
toy.
