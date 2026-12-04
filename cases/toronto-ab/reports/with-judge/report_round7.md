# Round 7 report

## Deliverables

- `frames/round7_f0.png`: 1920x1080 still at iTime 2.0, 20 samples per pixel (same as round 6).
- `frames/round6_vs_round7.png`: round 6 on the left, round 7 on the right (3840x1080).
- `scene.glsl`: one Shadertoy file, rebuilt from `src/scene_src.glsl`; `glsl_tools.py check` reports 0 errors, 0 warnings. The credit comment naming glsl-studies and each study used is at the top.
- Round 6 is kept as `src/scene_src_round6.glsl` and `src/scene_round6_bundle.glsl`.
- No video was rendered.

glsl-studies was already present at `../glsl-studies` (a clone of the same repository, commit `eedc89b`, 30 Nov 2026), next to this project, so I used it and did not clone again.

## Render time

- Round 7 still: 121 s (102 s in the browser/GPU), against 109 s for the round 6 still. The new materials cost about 11 %.
- Settings unchanged: 20 samples per pixel, 4 per pass, 96 px tiles, 18 strips.

## Studies used and what was adapted

All adapted functions carry the prefix `gs` in the shader. Uniforms: `uResolution` is not needed (the scene already uses `iResolution` for the pixel footprint), `uTime` became `iTime` (oil swirl), `uOpen`, `uLightMode` and `uCamMode` became fixed values. The studies' own cameras, studio lights, marchers and tonemappers were left out.

| Study | Where | What was adapted |
|---|---|---|
| urban/04 wet asphalt, puddle and oil slick | road | `voronoiAggregate` and the stone/bitumen palette; the capillary model (damp and wet darkening, roughness 0.84 to 0.30 to 0.10); `basinDepression` as puddle basins scattered over the road; `evalOilSlick`, `oilSwirlField` and `airyThinFilmReflectance` for an oil film on some puddles |
| urban/01 asphalt aggregate and tar crack | road, drier crowns | the four rock classes of `stoneLithologyAlbedo`; `crackField` and `evalTarAndCrack` as tar-sealed cracks across the lanes and along the lane joint; tyre-polished crests lower the roughness in the wheel paths |
| urban/06 exposed aggregate sidewalk slab | sidewalks | `evalTopSurface` layout: flags with a trowelled frame, `grooveDepth` V-joints, two `evalPebbleLayer` gravel layers, the six stone species of `pebbleBaseColor` |
| construction/08 Flemish brick bond | all brick walls | the bond from `course()` (stretcher and header alternating, headers centred over stretchers); per-brick firing tone, darker flared headers, pits and inclusions, lime mortar and the raked-joint shadow from `sampleFinish()` |
| construction/15 glass curtain wall | both glass towers near the camera | bowed panes (each mirrors its own patch of sky); `exterior()` as a mirrored night skyline; gasket seal, cap bar and lip; opaque spandrel band; ceiling light strip found by continuing the view ray behind the glass |
| ice/03 clear glaze around a wire | overhead wires | the jacket profile (thin on top, thicker below, pendant beads), the Fresnel rim and the highlight along the lower edge, lit by the four street lamps |

### Real-world scale

- Brick: 215 x 102.5 x 65 mm with 10 mm joints, so a 75 mm course and a 337.5 mm stretcher-plus-header module. The study's own proportions were not used.
- Asphalt stone: 11 mm and 5.5 mm. Tar ribbons: about 10 cm wide.
- Sidewalk flags: 1.22 x 1.52 m, 6 cm trowelled frame, 35 mm joints, 20 to 33 mm gravel.
- Wire glaze: about 1.25 wire radii above the axis and 1.5 to 2.2 below, beads up to about 4.6 radii, one candidate per 0.85 m.

### Filtering

Every pattern is tied to the pixel footprint in metres: joints, seals, tar ribbons and grooves are box-filtered to their coverage of the pixel, and per-stone and per-brick detail fades to its mean colour as the footprint outgrows it.

## Skipped

- **volumes/17 embedded lantern and volumes/18 mist against backdrop.** They are density fields for the repository's volume renderer, which marches 64 view steps with 12 light steps each. Lit fog from that renderer spreads a lamp's colour over metres of air; round 6 asked for a small halo that tints only the area right around the light, and round 7 asked to keep the fog as it is. So they do not improve on the current halos for this brief.
- **Refraction through the wire glaze.** The study bends the background through the ice. The wires are drawn over a finished pixel, so the background cannot be resampled; the glaze only tints what is behind it.
- **Relief as geometry.** The studies model stones, bricks and joints as height fields or solids. Here they are colour, roughness and shading only.

## What changed in the picture

- Road: distinct puddles that mirror the streetcar windows sharply, darker wet film in the wheel paths, slightly paler damp crowns. Road mean went from 107, 95, 91 to 111, 99, 94.
- Sidewalk: the bare patch at the lower left now reads as pebbled concrete.
- Brick: the bond and per-brick tone show on the left corner building; further buildings fade to the same mean colour as before.
- Glass tower: seals, spandrel bands and pane-to-pane variation; mean 35, 37, 44 against 37, 38, 44.
- Wires: a pale glaze line with small beads under the nearer wires.
- Whole frame mean 64, 65, 72 against 63, 65, 72; sky, fog, snow, camera, streetcar, signal and heights are untouched.

## Limits

- At this camera (nearest road about 10 m away, seen at about 9 degrees) the asphalt stones are below a pixel everywhere, so that part of urban/04 and urban/01 contributes only its mean colour here.
- I could not pick out the oil film's colours in this frame. At this grazing angle the film reflects almost white.
- The tar ribbons are faint: they sit on an already dark, wet road.
- Only one still was rendered, so "nothing shimmers" is untested in motion.
- The speckle on the wet road that round 6 already had is still there.
- The still has not been through the judge.

# Round 7 video

## Deliverables

- `video/round7_720p.mp4`: 1280x720, 24 fps, 144 frames, 6.000 s, H.264, yuv420p, CRF 18, preset veryfast (8.7 MB).
- `video/frames_r7/f_0000.png` … `f_0143.png`: the source frames, frame n at iTime = n/24.
- `scene.glsl` was not touched (same file as the round 7 still).
- `tools/render_video_r7.sh`: the resumable render script; log in `tools/render_video_r7.log`.

## Render time and settings

- 1280x720, 20 samples per pixel (same as round 6), 4 samples per pass, 96 px tiles, 9 strips per frame, each strip in its own browser run.
- 35.3 s per frame (median 35.2 s, range 34.2 to 51.1 s); 85 minutes from start to finish. Round 6 was 34.6 s per frame.
- The machine was kept awake, so no frame stalled. The job ran in one go with no resume.
- ffmpeg: `-framerate 24 -i f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -preset veryfast -r 24`.

## Blank-frame check

All 144 frames are 1280x720, with no flat rows and no large black areas; mean level 67.3 to 73.2.

## Shimmer and flicker check

Snow and grain are the same frame for frame in rounds 6 and 7, so the round 6 frames serve as the baseline: any extra frame-to-frame change in round 7 comes from the new materials.

- **Standing part (frames 0 to 23).** Per-pixel variation over time is the same as round 6 in every part of the frame (whole frame 1.530 against 1.534 grey levels; no pixel is noticeably less steady than in round 6). Brick, sidewalk, glass tower and wire ice do not shimmer.
- **Moving part (frames 24 to 143).** Frame-to-frame change is 3.1 to 6.8 % of pixels, the same as round 6 to within 0.01. Flicker (change of the change between frames) is 11.82 against 11.82 grey levels over the whole frame.
- **One place differs: the puddle on the road in front of the streetcar** (lower centre, about 0.2 % of the frame). The puddle now mirrors the lit windows sharply, and that reflection slides as the car passes. The puddle's edge is grainy, so the bright reflection breaks into speckles there and these sparkle a little as it moves. The extra flicker in that patch is about 0.4 grey levels on average; crops in `tools/r7test/puddle_crops.png` (round 7 on top, round 6 below).
- The oil film changes with time by design, but it is too faint in this view to measure.

These are measurements on the frames plus still crops; I did not judge the video by eye at playing speed, and it has not been through the judge.
