# Toronto A/B test: the same agent, with and without the judge

Two separate agent sessions built the same scene as a single GLSL shader. Same model, same
brief, same reference, same tools, same prompt every round. The only difference: one side
also had render-judge, and ran it after rounds 1 to 3.

[![Without judge (top) vs. with render-judge (bottom), round 7](media/ab_round7_poster.jpg)](media/ab_round7.mp4)

Top: without the judge. Bottom: with render-judge. Click the image for the video
([ab_round7.mp4](media/ab_round7.mp4), 6 s, 1280x720). Each side on its own:
[without judge](media/without_judge_round7.mp4), [with judge](media/with_judge_round7.mp4).

## Setup

| | Without judge | With judge |
|---|---|---|
| Model | Fable 5.2 (Medium), its own session | Fable 5.2 (Medium), its own session |
| Brief | [brief.txt](brief.txt) | the same file, byte for byte |
| Reference | [reference.jpg](media/reference.jpg), an image Ata Koylan generated | the same |
| Building skill | [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills) | the same |
| Judge | none | render-judge, run after rounds 1, 2 and 3 |
| Output | one Shadertoy-compatible fragment shader per round | the same |

Every round, both sides received the same scene instruction. The reference is AI-generated,
not a photo: the task was to rebuild its composition, light and weather in code.

## What the judge changed, with evidence

Every point below links to the report where it happened.

**1. It measured that the shadows were lifted, and the agent darkened the scene.**
Round 1 judge: *"Frame mean 0.300 vs 0.262 and p5 0.114 vs 0.084 in the reference: shadows
are lifted"* ([judge_round1.md](reports/judge/judge_round1.md)). In round 2 the agent cut the
ambient light to about a third ([with-judge/report_round2.md](reports/with-judge/report_round2.md)).
Without a judge, the other side went the opposite way in round 4: *"Street lamps about 50 %
stronger and ambient light about 50 % stronger"*
([without-judge/report_round4.md](reports/without-judge/report_round4.md)).

**2. Its observation exposed a real bug in the code.**
Round 1 judge: *"No surface is lit by a nearby lamp or window"*, and for the street lamps:
*"missing"* ([judge_round1.md](reports/judge/judge_round1.md)). While fixing it, the agent
wrote: *"Found and fixed a bug: the street-lamp cone test was inverted, so lamps lit nothing
below them"* ([with-judge/report_round2.md](reports/with-judge/report_round2.md)). Neither the
agent nor its user had noticed it in round 1.

**3. It turned "the tower looks wrong" into checkable targets.**
Round 1 judge: *"the CN Tower is a pale chalk needle with a thin disc instead of the dark,
floodlit, heavy-podded tower in the reference"*. By round 2 the tower read as the CN Tower
(dark shaft, light strip, layered pod), snow sat on the wires as broken clumps and the curb
banks became lumpy ([with-judge/report_round2.md](reports/with-judge/report_round2.md)).

![Round 2: without judge (left) vs. with judge (right)](media/round2_without_vs_with.jpg)

**4. It ranked what still said "render", and the agent fixed it in that order.**
Round 3 judge, verdict REWORK: *"a direct-lit, shadowless, pin-sharp model"*
([judge_round3.md](reports/judge/judge_round3.md)). Round 4 added soft shadows from every lamp
and both headlights, depth of field focused on the streetcar nose and blurred road
reflections ([with-judge/report_round4.md](reports/with-judge/report_round4.md)).

![Round 4: reference, without judge, with judge](media/compare_round4.jpg)

![With judge, rounds 1 to 4](media/with_judge_rounds_1-4.jpg)

**5. It caught its own tool's false alarm.** `motion.py` reported the snow as "in place".
The judge overlaid four frames, showed every flake moving down-left, and overrode the script
(all three judge reports). That false alarm is a known limit of `motion.py` (layers falling at
different speeds); see the main README.

**6. It checked the agent's claims, and here they were mostly honest.** Rounds 1 and 2:
0 false claims; round 3: one minor false claim (a light strip "graded brighter toward the
base" that the pixels do not show). The judge's main job in this test was direction, not
catching false claims. For a test where it caught many, see [../blind-test](../blind-test).

## Rounds

| Round | What changed | Judged |
|---|---|---|
| 1 | First build | yes |
| 2 | Judge's fixes: light, tower, snow, road | yes |
| 3 | Judge's fixes. The side without a judge widened the tower 1.32x and modelled the streetcar at 22.5 m instead of 30 m to match the framing; heights unchanged | yes |
| 4 | Real-time requirement dropped for realism. With judge: shadows, depth of field, blurred reflections | no |
| 5 | Video: the light turns green at 1 s and the streetcar pulls away (about 1.3 m/s²) | no |
| 6 | Fog (about 700 m visibility) and heavier snow | no |
| 7 | Materials adapted from [gokayfem/glsl-studies](https://github.com/gokayfem/glsl-studies): wet asphalt, tar cracks, sidewalk slabs, Flemish brick bond, glass curtain wall, glazed ice on the wires | no |

Round 7 stills: [without judge](media/without_judge_round7.jpg), [with judge](media/with_judge_round7.jpg).

## Cost

Rendered offline on an Apple M2, 1280x720, about 16 to 20 samples per pixel: about 3.7 s per
frame without the judge and about 35 s per frame with it. The judge's fixes (shadows, depth of
field, glossy reflections) are what cost the time. The heavier scene also hung the GPU twice
until the renderer was changed to draw small strips with a few samples per pass.

## Process notes

So that "same prompts" can be checked:

- Round 5: the with-judge side first received a version with a second streetcar. It was
  cancelled before rendering finished, and both sides then built the same one-streetcar
  version.
- Round 6: the without-judge side first received an earlier fog prompt. That result was set
  aside, and both sides then built from the same revised prompt.
- Round 4: after the GPU hangs, the with-judge side received extra instructions about how to
  render (strips, samples per pass). They changed the renderer, not the scene.
- From round 5 on, the without-judge side was told to wait until the other render finished, so
  the two never shared the GPU. That message changes scheduling only.

## Limits

- Not a photo. Rendered offline frame by frame; the shaders are too heavy to run live.
- One scene, one model, one run per side. This shows what happened here, not a rule.
- Rounds 4 to 7 were not judged; round 4 applied the round 3 judge's fixes.
- The with-judge side lowered the tower by 10 m (1.8 %) in round 4 to bring the pod down in
  frame ([with-judge/report_round4.md](reports/with-judge/report_round4.md)).
- Realism was judged by eye. No blind viewer test was run.

## Files

```
brief.txt                     the brief both sides received
media/                        reference, comparison stills and videos
reports/judge/                render-judge reports, rounds 1 to 3
reports/with-judge/           the building agent's reports, with-judge side
reports/without-judge/        the building agent's reports, without-judge side
```

Rounds 5 and 6 on the without-judge side, and round 6 on the with-judge side, were reported
in the session rather than as files.
