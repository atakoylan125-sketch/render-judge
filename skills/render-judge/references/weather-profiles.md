# Weather and light profiles: what must be true in the real world

When the brief names a weather or time of day, open the matching profile and check every
line against the frames. Each line is something a viewer expects without knowing why;
when it is missing, the scene reads as fake. Mark each line `present`, `missing`,
`not checkable` (and what would settle it), and write a fix for each `missing`.

Combine profiles when the brief does (rainy night = rain + night city).

## Night city (base for every night scene)
- Low clouds or haze glow from below with city light (sky glow): the sky is not black, it is
  a dim warm or neutral gray near the horizon, darker overhead. Stars are not visible.
- Light comes from many small sources, each with its own color: warm (old sodium, tungsten,
  windows), neutral or cool white (LED street lights, screens). Colors stay separate.
- Most of the frame is dark; detail lives near light sources. Shadow areas still hold faint
  shape (no pure black), but they are clearly darker than lit areas.
- Lit windows vary: some dark, some warm, a few cool, different brightness, blinds and
  curtains. Not a uniform grid.
- Every visible light source lights something near it: a wall, the ground, a car roof.

## Rain
- Surfaces get darker and more reflective; dry patches under cover stay matte.
- Puddles and wet asphalt reflect light sources as vertical streaks below the source,
  longer on rippled water.
- Rain is mostly visible where it crosses light or is backlit; against dark areas it almost
  disappears. Streaks, not dots. Fall speed about 6 to 9 m/s for normal drops.
- Drops hitting water make rings that appear, expand and fade; drops hitting hard surfaces
  make small splashes.
- Water runs: streaks down glass and painted surfaces, drips from edges, gutters flowing.
- Halos around lights from mist and wet air; headlights show visible beams.
- Everything shares one wind direction.

## Snow
- Snow falls slowly (about 0.5 to 1.5 m/s) and sways; flakes near the camera are larger,
  blurrier and faster on screen than far ones.
- Snow settles on surfaces that face up: roofs, ledges, window sills, branch tops, car
  roofs, railings. It does not cling to vertical walls (except wind-driven on one side).
- Ground snow is bright and scatters light, so a snowy night is lighter than a rainy one;
  under city light the snow and low clouds take on the city's warm tint.
- Contrast drops with distance faster than in clear air; distant lights soften.
- Falling snow is visible against dark backgrounds as faint specks, bright inside light cones.
- Tracks, ruts and dirty slush where people and cars pass; clean snow where they do not.

## Fog and mist
- Contrast falls off exponentially with distance (Koschmieder: visual range is about 3.9
  divided by the extinction coefficient). Meteorological fog means visibility under 1 km.
- Far objects shift toward the fog color and lose detail before they lose outline.
- Light sources get halos; beams (headlights, lamps, windows) become visible volumes.
- Fog is often denser low over water and in valleys, thinner higher up.
- Objects inside the fog are lit by the fog's scattered light: no hard shadows far away.

## Overcast day
- Light comes from the whole sky: soft, nearly shadowless, low contrast, cool-neutral.
- Contact shadows and ambient occlusion carry the shape instead of hard shadows.
- Glossy surfaces reflect a bright, flat sky; colors look slightly muted.

## Sunset and golden hour
- Low sun: long shadows, warm light on faces turned toward the sun, cool blue in shadows.
- Sky gradient from warm near the sun to blue opposite; clouds lit from below.
- Haze near the horizon glows; buildings toward the sun become silhouettes with rim light.

## Reflections (every profile)
- Fresnel: every surface reflects more at grazing angles; water and wet ground almost mirror
  near the horizon, show the bottom or the surface looking down.
- A reflection sits on the vertical line below its source and is darker than the source.
- Glass reflects the opposite side of the street; at night, lit interiors show through
  where the outside is darker than the inside.
- Metal tints its reflections with its own color; paint has a clear-coat reflection on top
  of its color.
