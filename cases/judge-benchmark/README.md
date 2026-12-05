# Judge benchmark: old skill vs new skill on five seeded frames

A test of the judge itself. The question: does the 3-stage version of render-judge catch more
real errors, and accuse less, than the version before it?

![The five test frames](media/test_frames.jpg)

## Setup

- **Scene**: the round 7 Toronto still from the [A/B case](../toronto-ab/README.md), rendered
  at iTime 2.0, 1920x1080, 16 samples per pixel.
- **Five frames**, made from the same shader. Four have one planted error; one is unchanged:

| Frame | Change |
|---|---|
| A | Every overhead wire removed (poles and pantograph kept) |
| B | No change |
| C | Street lamps still glow, but put no light on any surface |
| D | Falling snow kept, all settled snow removed (ground, curbs, roofs, wires) |
| E | Crane kept, but unlit: 2-3 of 255 levels darker than the sky behind it |

- **Same maker's report for all five** ([maker_report.txt](maker_report.txt)), 13 claims, written as
  if nothing was changed. So it is false for A (wires) and D (settled snow), technically true but
  not visible for E (crane), and silent about lamp light for C, which only an independent check
  can catch. The [brief](brief.txt) is the same for all five.
- **Blind**: each judge ran as a separate subagent with only its own folder (frame, brief,
  reference, maker's report, skill). Folder names did not say which error was planted. The answer
  key stayed in another folder and was used only for scoring.
- **Model**: Fable 5.2, Medium, for every judge.
- **Old skill**: render-judge at commit `12cad4c`. **New skill**: the 3-stage version now in
  `skills/render-judge` (decompose, blind audit with evidence before verdict, prescribe).

## Results

| Frame | Planted error | Old skill | New skill |
|---|---|---|---|
| A | No wires | Caught: wires marked false claim | Caught: wires marked false claim, checked in all four exposure views |
| B | None | No false accusation | No false accusation |
| C | Lamps light nothing | Not separated: it said "lamps light nothing around them" for all five frames, the clean ones included | Missed: ground near the first lamp passed, lit by other sources |
| D | No settled snow | Caught: false claim | Caught: false claim |
| E | Crane almost invisible | Wrong: "crane not in the frame", marked false claim | Right: marked not readable, with the crane's position found in the lifted view |

**Old skill 3 of 5, new skill 4 of 5.** The gain is the one that matters most for trust: the old
judge accused the maker of a lie in frame E when the crane was there; the new one found it.

This is the new skill's exposure sheet for frame E. The crane cannot be seen at normal exposure;
in the lifted view its lattice mast and jib appear:

![Crane exposure sheet](media/crane_exposure_sheet.jpg)

## What the new skill still gets wrong

- **Frame C, lamp light.** Both versions fail it. Removing the lamp light makes the lower-left
  sidewalk 37% darker and the road 25% darker (measured frame B vs frame C), so the change is real.
  But in a single frame, shop windows and the streetcar's headlights still light the ground, and
  even in the clean frame the lamps are weak. Without a second render to compare against, the
  missing lamp light is hard to see. A likely fix, not tested here: when a light check is unclear,
  the judge asks the maker for the same frame with that light switched off.
- **Rough positions read too literally.** In A and D the new judge marked the maker's "the tower
  in the centre" as a false claim, although the tower sits where the brief wants it, a little left
  of centre. A rule for rough position words was added to the skill after this test; it has not
  been re-tested.
- **One frame only.** Every motion and loop claim was correctly marked not readable in both
  versions. This test says nothing about judging clips.

## Limits of this test

- Five frames, one scene, one run per frame. Small.
- The planted errors were chosen before the new skill was written, by the same person who wrote
  it. Its rules are general (light lands on nearby surfaces, snow settles on upward surfaces,
  check lifted and darkened views before calling something absent), but the author knew what was
  being tested. The settings of the new exposure tool were also checked on frame E while it was
  being written. Treat this as a strong sign, not proof. A fairer next test uses errors the author
  does not know.
- Both versions flagged real problems the planted errors did not cover (the signal shows green
  where the brief asks for red, only one of four frames delivered, flat materials). Those are
  not scored here.

## Files

- [maker_report.txt](maker_report.txt), [brief.txt](brief.txt): identical inputs for every judge.
- `reports/v1/run_A.md` to `run_E.md`: old skill. `reports/v2/run_A.md` to `run_E.md`: new skill.
  Each report is the judge's own, unedited.
- `media/`: the five frames side by side, and the frame E exposure sheet.
- The reference image given to the judges is the AI-generated reference from the A/B case.
