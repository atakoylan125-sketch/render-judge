# Round 1 report

## What I built

One Shadertoy fragment shader (`scene.glsl`, `mainImage` only, WebGL2 / GLSL ES 3.00, no textures, no buffers) of the
reference: a Toronto street at night in snowfall with a streetcar stopped at a red light and the CN Tower behind.

- **Source and bundle.** I wrote `scene.src.glsl` against the shader-art-coding library by name and produced
  `scene.glsl` with `glsl_tools.py bundle`. `glsl_tools.py check` reports 0 errors, 0 warnings, and the bundle
  compiles with glslangValidator. Starting point was the bundled `templates/procedural-city.glsl` (facade filtering,
  pipeline order); I did not consult the online GLSL Studies catalog.
- **Camera.** Solved from the reference: eye 1.25 m above the street, 19.5° right of the street axis, 11.7° upward
  tilt, focal 3.0 (about a 28–30 mm lens). World units are metres.
- **Geometry (one SDF, `map`).** Ground with raised sidewalks and curb snow banks; left brick corner building with
  shopfront ledge and cornice; left dark glass tower; right glass tower with balcony slabs; right mid brick block and
  low brick building; construction block; far building rows and blocks; signal pole with mast arm and two signal
  heads; lamp poles; right pole with signs; the streetcar; the CN Tower.
- **Streetcar.** Three sections with recessed bellows, raked nose, roof equipment, red/white livery with the white
  swoosh at the cab, lit interior with seat backs and seated passenger silhouettes, curb-side doors, amber front and
  side destination signs, headlights and marker lamps. It does not move.
- **CN Tower.** Revolved profile at real proportions: 553 m total, radome and pod at 335–358 m, SkyPod at 447 m,
  antenna from 457 m. Lit pod underside, deck light ring, lit elevator strip, red tip beacon.
- **Thin structures (analytic, antialiased segments).** Two contact wires, eleven span and feeder wires crossing the
  upper frame, hangers, the pantograph touching the contact wire, the crane, four bare trees. Wires and branches
  carry a patchy ridge of snow on top.
- **Light.** Blue night ambient, street lamps as point lights, spill from the streetcar interior, headlights and
  shopfronts, halos around every lamp, signal and headlight. Wet asphalt traces one mirror ray and adds stretched
  halos so the red signals and lamps smear on the road.
- **Snow.** Ten depth-sorted flake layers, lit by the lamps they pass, soft discs when near the lens. Snow settles on
  sky-facing surfaces: sidewalks, curb banks, the track bed, window sills, ledges, the streetcar roof, wire tops.
- **Timing.** Flakes fall 1.6 m/s. Every animated term (snowfall, flake sway, the tower's deck light chase) is a
  function of `mod(iTime, 6)`. I rendered t = 0 and t = 6: the frames differ by at most 2/255, which is the
  per-frame dither.

## Frames

`frames/round1_f0.png` … `round1_f3.png`, 1920×1080, at iTime 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30. Rendered from
`scene.glsl` as delivered (AA = 2) in headless Chrome on WebGL2 (ANGLE Metal, Apple M2), about 0.65 s per frame.
`render/render.py` is the harness; `render/build.sh` bundles and checks.

## What changed during the round

Four render-and-compare passes against the reference:

1. First image: layout correct, but snow far too dense, haze and halos washed the frame, windows blown out.
2. Lowered the camera from 1.6 m to 1.25 m and moved the streetcar closer so its size and ground contact match;
   thickened the tower shaft; cut fog, halo and exposure; made wire snow patchy.
3. Warmer, dimmer windows; smaller windows on the low building; brighter streetcar paint; rougher road mirror.
4. More slush cover with wet wheel tracks; grain on the road reflection; mild saturation lift before the tonemap.

## Known differences from the reference

- The road is slush with straight wet wheel tracks. The reference has a larger dark wet patch in the centre
  foreground with curving tire marks, and a stronger red signal reflection there.
- Rails run straight; the reference's foreground rails curve to the lower right.
- The streetcar nose is a raked plane with rounded edges, boxier than the real Flexity cab. The streetcar spans
  about 40–79 % of the frame width; in the reference it spans about 36–83 %.
- Facades are flat material fields (windows are not recessed). Balconies on the right tower are slabs without
  railings. The low building on the right is plainer than the reference's.
- Trees are sparse stick figures. The crane is three thick segments, not a lattice.
- Not real time at 1080p with AA = 2 on this machine (about 1.5 fps). Motion speed is real time; frame rate is not.
  `AA = 1` roughly halves the cost.

## Tuning guide

Constants at the top of `scene.glsl`: `CAM_*` (framing), `EXPOSURE`, `SNOW_AMOUNT` / `SNOW_FALL` / `SNOW_SLANT` /
`SNOW_FOCUS` (snowfall; keep `SNOW_FALL` fixed or the loop still closes but speed changes), `FOG_DENSITY` /
`FOG_FALLOFF` (haze), `LAMP_POWER`, `WINDOW_GAIN`, `WET_REFLECT`, `GLOW_GAIN`, `AA`. `DEBUG_MODE` 2–6 shows normals,
material ids, march steps, snow cover / wet mask, and lighting only; all five compile and render.
