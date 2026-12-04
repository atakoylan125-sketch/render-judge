# Round 5 report

## Deliverables

- `video/round5_720p.mp4`: 1280x720, 24 fps, 144 frames, 6.0 s, H.264, yuv420p, CRF 18, preset veryfast (5.7 MB).
- `video/frames_r5b/f_0000.png` … `f_0143.png`: the source frames, frame n at iTime = n/24.
- `scene.glsl`: round 4 scene plus the moving streetcar and the signal change, rebuilt from `src/scene_src.glsl`.
- `tools/render_video_r5b.sh`: the resumable render script; log in `tools/render_video_r5b.log`.

## Render time and settings

- 1280x720, 20 samples per pixel (same as round 4), 4 samples per pass, 96 px tiles, 9 strips per frame, each strip in its own browser run.
- 35.0 s per frame on average (about 25 s of it in the browser/GPU); 144 frames took 84 minutes of render time in total.
- No strip needed a retry.
- ffmpeg: `-framerate 24 -i f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -preset veryfast -r 24`.

## What changed in the scene

- **One streetcar.** It is the round 4 car in the round 4 position. There is no second car.
- **Motion.** It stands still until 1.0 s, then acceleration rises smoothly from zero to 1.3 m/s² over roughly half a second and holds there. By 6.0 s it has travelled about 15 m and is doing about 6.3 m/s (23 km/h).
- **Direction.** The car moves the way its headlights point, which is toward the camera side and out to the right of frame. Its nose leaves the frame at about 4 s; the rear section is still in frame at 6 s.
- **Lights that travel with it.** The headlights, the window spill on the snow and road, the lit flakes around it and its reflection in the wet road all move with the car.
- **Signal.** Red until 1.0 s, then green, and it stays green. The lit lens moves from the top to the bottom of each head, and the glow, the light it throws on nearby surfaces and the wet-road reflection turn green with it.
- **Motion blur.** Each of the 20 samples takes its own time within a 1/48 s shutter, so the moving car is blurred along its path. This was not in the brief; nothing that stands still is affected.
- Everything else is as in round 4.

## Checks

- `glsl_tools.py bundle` + `check`: 0 errors, 0 warnings.
- All 144 frames are 1280x720 with no flat rows and no black pixels; mean level 72.6–78.2.
- Frames 1–23 differ from the previous frame in 1.2–1.3 % of pixels (snow and grain only): the car is at rest.
- From frame 24 the frame-to-frame change rises steadily to about 5.9 % with no step, so the start has no jump.
- A contact sheet of frames 0, 23, 26, 48, 96 and 143 (`tools/r5test/final_sheet.png`) shows red at 0 and 23, green from 26 on, and the car moving right.
- The video has 144 frames at 24 fps and lasts 6.000 s.

## Not done, or worth knowing

- The red bars further down the road are still there after the change. They come from the distant red signals and tail lights of round 4, which were left alone.
- The video has not been through the judge.
- Frames f_0000 to f_0007 were rendered before the signal change. A test frame at 0.958 s is byte-identical with and without it, so they were kept.
- Leftovers that can be deleted: `video/frames_r5/` (101 frames of the cancelled two-car version), `tools/r5test/`, `tools/strips/`, and `src/scene_src_round5_two_cars_discarded.glsl`.
