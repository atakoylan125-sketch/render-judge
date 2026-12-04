# Round 4 report

## Deliverables

- `scene.glsl`: bundled Shadertoy shader (`mainImage` only), rebuilt from `src/scene_src.glsl`.
- `frames/round4_f0.png` … `round4_f3.png`: 1920x1080 at iTime = 2.0, 2.0+1/30, 2.0+2/30, 2.0+3/30.
- `frames/loop_check/round4_t0.png`, `round4_t5.9667.png`, `round4_t6.png`: iTime 0, 5.9667 and 6.0, for checking the 6 s loop from pixels.
- `judge_round3.md`: the independent judge's report on round 3 (separate subagent, no access to the shader source; scratch files in `judge_work/round3/`).
- `tools/render.py`, `tools/render_round4.sh`: the offline renderer and the script that produced the frames.

## Render time

- One 1920x1080 frame at 20 samples per pixel takes about 85 s (about 66 s of that in the browser/GPU, the rest is pauses between strips). The first frame of a run took 101 s.
- The shader is not real-time any more; in the Shadertoy editor lower `AA` (top of the file) to 1 or 2 for a live preview.

## Judge verdict on round 3

REWORK: still read as CGI at a glance. Its ranking: no shadows or occlusion, the streetcar, a pinhole camera look, the ground, snow and lit air, buildings and street furniture, tower pod details, tone.

## What changed in the scene, by judge finding

1. **Shadows.** Every street lamp, the two off-screen lamps and both headlights now cast soft shadows (one shadow march per light per surface hit). The streetcar, poles and buildings shadow the ground and each other.
2. **Streetcar.** A second, wider clear-coat highlight lobe on the paint. The nose base no longer flares forward. The underframe is narrower and black, which removes the flat red plate under the nose reported in round 3. Windshield is darker.
3. **Camera.**
   - 20 samples per pixel (was 2).
   - Thin-lens depth of field focused on the streetcar nose (17 m), aperture radius 11 mm.
   - Road reflections are blurred by jittering the mirror direction per sample instead of one sharp mirror ray.
   - Exposure 1.08 to 1.0.
4. **Ground.** Sidewalks are mostly wet with snow patches. Pale slush ridges run beside the wheel paths, including the curved paths turning at the corner. Road mirror is a little weaker.
5. **Snow and air.** About twice the flake density; flakes near a lamp are lit about three times more strongly, with a lower base level elsewhere.
6. **Buildings and props.** The left corner building has real recessed windows and recessed shopfront glass. Snow on mid-ground wires no longer flares into white bars. The fixed white disc on the low building (a work light) is dimmed.
7. **CN Tower.** The tower sits 10 m lower, which moves the pod down in frame toward the reference. This departs from the brief: every height on the tower now reads 10 m low against street level (1.8 % of its height). The light strip is graded from dim under the pod to bright near the base.

## What changed in the render setup

Round 4 first produced one good frame and three blank ones. The cause was not frame time alone: the GPU dropped its context whenever all 20 samples were drawn in a single draw call, even in 6 px tiles; 8 samples per draw was fine.

- `tools/render.py` now draws 4 samples per pass and keeps the running sum in a float buffer, in 96 px tiles, one tile per browser task.
- Each frame is split into 18 horizontal strips, each in its own short browser run, with retries at smaller tile sizes and a cache so an interrupted frame resumes.
- A strip that comes back flat is rejected, so a blank frame can no longer be saved.
- The shader has a small `#ifdef ST_ACCUM` branch in `mainImage` that only this renderer switches on. On Shadertoy the ordinary loop runs.

A first version of this renderer had a bug (the sample sum was read from the wrong rows in every strip but the first), which gave dark, banded frames. Those were discarded; the delivered frames come from the fixed version.

## Checks on the delivered frames

- `glsl_tools.py bundle` + `check`: 0 errors, 0 warnings.
- All seven frames are 1920x1080 with no flat rows and no black pixels; mean level 72.3–72.4 in each.
- The re-rendered `round4_f0` matches the one good frame from the old single-pass renderer to within 1/255 on every pixel, so splitting the samples did not change the picture.
- No strip seams: in the snow-free median of the four frames, the row-to-row step at strip boundaries is 3.44, the same as elsewhere.
- f1, f2 and f3 differ from f0 in 1.33–1.36 % of pixels (by more than 30/255): flakes and grain. Each frame differs from the snow-free median in about 0.6 % of pixels. In the streetcar region the median difference between f0 and f3 is 2/255.
- Loop: iTime 0 and 6 are byte-identical; 5.9667 to 6 changes 1.31 % of pixels, the same as any consecutive pair.

## Measurements against the reference (mean RGB, 960 px wide)

| Region | Reference | Round 3 | Round 4 |
|---|---|---|---|
| Whole frame | 68, 66, 73 | 74, 71, 81 | 70, 68, 78 |
| Sky top | 40, 60, 89 | 44, 62, 92 | 42, 59, 88 |
| Sky near horizon | 100, 87, 103 | 112, 96, 110 | 109, 93, 107 |
| Left brick building | 47, 33, 27 | 56, 38, 39 | 51, 33, 35 |
| Right tower | 42, 44, 47 | 43, 44, 52 | 40, 41, 49 |
| Road | 102, 83, 78 | 108, 97, 94 | 113, 103, 98 |
| Snow, lower right | 109, 93, 89 | 132, 126, 123 | 141, 134, 130 |
| Streetcar | 100, 78, 72 | 115, 98, 101 | 114, 98, 100 |

## Not fixed, or only partly

The frame still reads as a render, not a photograph.

- The ground is brighter and cooler than the reference; the snow in the lower right moved further from it this round.
- The streetcar still has flat livery panels, silhouette passengers on a bright backdrop, no wheels or bogies, and no strong highlight on the red paint.
- Tower and far-street windows are still similar amber panels; the far shopfront row is a strip of flat panels.
- Snow banks are still smooth shapes; the red signal reflection is still several bars.
- The crane is solid, trees are thick tubes, and there are no cars, pedestrians, sign plates or hanger fittings.
- No real bloom (halos and star rays are drawn per light), no indirect bounce light.
- The judge's larger asks (a modelled streetcar interior behind real glass, real balconies, 32–64 samples) were not attempted.
- The round 4 frames have not been through the judge.
