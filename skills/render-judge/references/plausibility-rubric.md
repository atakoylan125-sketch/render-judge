# Physical plausibility rubric (Stage 2, part C)

These checks run on every image, whether or not the brief or the maker mentioned them.
They find what nobody claimed: a lamp that lights nothing was never "claimed wrong", it was
simply never checked. Write each line as: where, seen, verdict (PASS / FAIL / UNREADABLE).

## 1. Light lands on surfaces

For **each** visible light source (lamp, window, headlight, sign, screen, fire, moon):
- Find the surfaces within a few metres of it (ground, wall, snow, car body, people).
- Compare their brightness with the same kind of surface far from any source:
  `measure.py --roi near_lamp:... --roi between_lamps:...`. A lit patch should be clearly
  brighter (as a rule of thumb, at least 1.5 times the mean luminance) and warmer or cooler
  in the source's color.
- A source that glows but leaves its surroundings as dark as everywhere else is a FAIL:
  emission painted on, no light cast. This also catches inverted or broken light math.

## 2. Shadows and contact

- Objects resting on the ground (vehicles, posts, people, buildings) have a darker band or
  shadow where they touch it. Floating objects are a FAIL.
- Cast shadows fall away from their main light. Shadows pointing toward the light are a FAIL.
- Corners and crevices are darker than open faces.

## 3. Gravity and accumulation

- Things fall down and rest on top of things. Snow, dust, water and debris collect on the
  **upward-facing** surfaces (roofs, curbs, sills, car roofs, branches, wires) and not on
  vertical walls or undersides.
- If the air is full of snow, horizontal surfaces must carry some snow; if it is raining,
  the ground must look wet (darker, with reflections). Falling weather with no trace on the
  ground is a FAIL.
- Hanging things (wires, cables, signs) sag or hang straight down; they do not float.

## 4. Perspective and geometry

- Parallel lines in the scene (curbs, rails, rooflines, wires) converge toward shared
  vanishing points. A line that converges to the wrong point is a FAIL.
- The horizon is consistent across the frame.
- Objects show the faces their position allows; no face is visible that should be hidden.

## 5. Scale

- Doors (about 2 m), storeys (about 3 m), cars (about 4.5 m), people (about 1.7 m) agree with
  each other at the same depth.
- Famous objects keep their real proportions (compare with the reference).
- Objects shrink with distance at a consistent rate.

## 6. Atmosphere and depth

- Far objects have less contrast and drift toward the fog or sky color.
  `measure.py` reports `depth.near_over_far_contrast`; below about 1.2 outdoors is suspect.
- Fog and haze are thicker with distance, not painted evenly over the frame.

## 7. Reflections

- A reflection sits below its source on wet or glossy ground, stretched when the surface is rough.
- Bright sources near wet ground have a visible reflection; a strong source with none on
  clearly wet ground is a FAIL.

## 8. Motion (frames only)

Use `references/physics-checklist.md` and `motion.py`. With one frame every line here is
UNREADABLE.

## Thresholds are guides

The numbers above are rules of thumb for deciding where to look. A verdict always rests on
what you see in the region; a number alone never makes a FAIL. `motion.py` in particular can
raise false alarms on scenes with several depth layers; confirm by eye.
