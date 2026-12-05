# render-judge

An independent judge for agent-built 3D worlds: shaders, Blender, Three.js, Unity or Unreal
scenes, as stills or moving clips. The goal is a world that moves and behaves like the real
one. After your agent renders, run the judge in a separate session (or a separate subagent),
so the agent that made the work is not the one grading it. The judge works in three stages:

1. **Decompose.** It splits the brief and the agent's own report into small claims that can
   each be answered yes or no from one region of the image, and adds what the real world makes
   follow from the scene (a lamp must light the ground near it, falling snow must settle on
   surfaces that face up, a passing lit train must throw moving light on the platform).
2. **Audit blind.** Without the source code, it checks every claim against the pixels, at
   normal, lifted, darkened and local-contrast exposure, and writes the evidence before the
   verdict: PASS, FAIL, or UNREADABLE when the thing exists but a viewer cannot see it. Then it
   runs an independent physics check (light on surfaces, shadows and contact, gravity and
   accumulation, perspective, scale, atmosphere, reflections, motion) and locates the eight
   causes of the clay look. Every claim counts as unverified until the pixels prove it.
3. **Prescribe.** For each failure: the symptom, a target the next render must meet, and an
   optional technical hint. Then false claims, unreadable features, execution and prompt errors
   are separated, and only at the end comes the verdict.

**Comparing two versions** (for example with and without a change): the versions are
anonymised as Render 1 and Render 2, judged one at a time against the same claims, compared,
then compared again in the opposite order. Only conclusions that survive both orders are kept.

It never builds the scene. The agent that made the work does not grade it.

## Why

Agents verify that code compiles, not that the image looks right. They check that a feature
exists in the code, not that a viewer can see it. Two cases in this repo show what the judge
does about that:

**[Toronto A/B test](cases/toronto-ab):** two sessions of the same model built the same snowy
street as one GLSL shader, with the same brief, reference, tools and prompts. Only one had the
judge. The judge measured lifted shadows, its observation that no lamp lit anything exposed an
inverted light test in the code, and it ranked what still read as a render, round by round.

[![Without judge (top) vs. with render-judge (bottom)](cases/toronto-ab/media/ab_round7_poster.jpg)](cases/toronto-ab/media/ab_round7.mp4)

**[Blind test](cases/blind-test):** given only the render, the brief and the building agent's
own report, the judge checked 31 items and found 11 features the report claimed that are not in
the frame, each checked at normal, brightened and darkened exposure.

![Two false claims from the blind test](cases/blind-test/claims_card.png)

**[Judge benchmark](cases/judge-benchmark):** the judge tested on itself. Five frames of the same
scene, four with a planted error (no wires, lamps that light nothing, no settled snow, a crane
almost invisible) and one clean, judged blind by the old and the new version of this skill. Old:
3 of 5. New: 4 of 5, and the old version's one false accusation is gone. Both still miss the
lamps; the case says why.

## Install

Copy `skills/render-judge` into your agent's skills folder:

| Agent | Folder |
|---|---|
| Claude Code | `~/.claude/skills/` or `.claude/skills/` in the project |
| Cursor | `~/.cursor/skills/` |
| Codex | `~/.agents/skills/` |
| Antigravity / others | point the agent at `skills/render-judge/SKILL.md` |

The scripts need Python 3 with `numpy`, `scipy` and `pillow` (or run them with
`uv run --with numpy,scipy,pillow python3 ...`).

## Use

After your agent renders, open a separate session (or subagent) with the judge and ask:

> Judge this render with render-judge. Brief: `<prompt>`. Your own report: `<report>`.
> Reference: `<photo>`.

For motion, give it at least 3 frames at equal time steps:

```
python3 skills/render-judge/scripts/motion.py f0.png f1.png f2.png f3.png --dt 0.033 \
  --roi 0,1,0,0.4 --loop
```

Exposure sweep for any region (normal, lifted, darkened, local contrast):

```
python3 skills/render-judge/scripts/exposures.py render.png --grid 3x3 \
  --roi sky:0.30,0.70,0.00,0.40
```

Or measure a still directly:

```
python3 skills/render-judge/scripts/measure.py render.png --ref reference.png \
  --roi hero:0.40,0.50,0.00,0.40
```

## What is inside

```
skills/render-judge/
  SKILL.md                         the three stages and hard rules
  references/claim-decomposition.md  brief and report into atomic, checkable claims
  references/audit-protocol.md     evidence before verdict, PASS / FAIL / UNREADABLE, error types
  references/plausibility-rubric.md  independent physics check run on every image
  references/prescription.md       symptom, target, optional hint
  references/comparison.md         comparing two versions without position bias
  references/realism-diagnosis.md  eight causes of the fake look, symptoms, severity
  references/glsl-fixes.md         fixes per cause for GLSL shaders
  references/physics-checklist.md  gravity, wind, light, reflections, parallax, loops, with real values
  references/weather-profiles.md   rain, snow, fog, night city, overcast, sunset: what must be true
  references/derive-consequences.md  derive what must follow from each light, mover and weather in the scene
  scripts/measure.py               tone, detail, edges, depth, line direction, regions
  scripts/exposures.py             normal / lifted / darkened / local-contrast sheets per region
  scripts/motion.py                particle travel vs jitter, speed, direction, flicker, loop seam
  templates/report.md              report format
cases/judge-benchmark/            old vs new skill on five seeded frames, all ten reports
cases/toronto-ab/                  A/B test: same agent with and without the judge, videos and all reports
cases/blind-test/                  judge vs. the agent's own report: 31 items, crops at three exposures
cases/cn-tower/                    first test case: two shader versions and judge reports
```

## Design notes

The structure follows findings from research on language and vision models used as judges:

| Rule in the skill | Why |
|---|---|
| Split the brief and the report into atomic yes/no claims | A judge scoring the whole picture forgives missing parts when the overall image looks plausible; question-level checks catch them (TIFA, Hu et al. 2023) |
| Evidence before verdict, overall verdict last | A model that states its verdict first tends to justify it afterwards; writing the reasoning first gives more reliable judgements (G-Eval, Liu et al. 2023) |
| Every claim unverified until the pixels prove it; the judge never sees who made a claim | Vision-model judges show biases and hallucinate details, so nothing is passed on trust (MLLM-as-a-Judge, Chen et al. 2024) |
| PASS / FAIL / UNREADABLE, checked at four exposures | Forcing a yes/no on dark or tiny regions makes the judge guess |
| Anonymised versions, two passes in swapped order | Judges favour the first answer shown and the longer one (Judging LLM-as-a-Judge, Zheng et al. 2023) |
| Three stages, the audit without source code | Code shows what was intended; the judge must report what is visible |

## Limits

- Measurements are proxies. They support the judge's eyes and can mislead (for example, a bright light inside the
  "far" region inflates its contrast). The judge must say when a number is unreliable.
- A vision model can be lenient. The audit protocol forces evidence and anti-leniency checks,
  which reduces this but does not remove it. Calibrate by scoring a few results yourself.
- `motion.py` can report snow as "in place" when flakes fall in layers at different speeds.
  In the Toronto test the judge overrode it with a frame overlay every time. Check its verdict
  against an overlay before trusting it.
- A missing light can hide behind other lights. In the benchmark, lamps that lit nothing were
  missed by both versions because shop windows and headlights still lit the ground. When a light
  check is unclear, ask the maker for the same frame with that light off.
- Motion is measured from a few frames: it detects whether particles travel or jitter, their
  speed and direction, flicker and loop seams. It does not track individual objects.
- The two-version comparison (anonymised, swapped order) is written but has not been tested yet.
  The benchmark covers single frames only, one run per frame; repeat runs to measure consistency
  have not been done.
- The first domain pack is GLSL. Fixes for other tools (Blender, image models, video models)
  are not written yet.

## Credits

GLSL fix names refer to the library in [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills).
The Toronto test was built with shader-skills, with materials adapted from
[gokayfem/glsl-studies](https://github.com/gokayfem/glsl-studies) in its last round.

## License

MIT
