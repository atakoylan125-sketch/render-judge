---
name: render-judge
description: >-
  Independent judge for agent-built 3D worlds: shaders, Blender, Three.js, Unity, Unreal scenes,
  stills and moving clips. Breaks the brief and the building agent's own report into atomic
  visual claims, checks each one against the pixels (with normal, lifted, darkened and local-contrast
  exposure views) before giving a verdict, runs an independent physical plausibility check (light on
  surfaces, shadows and contact, accumulation, gravity, perspective, scale, weather, motion), and
  writes fixes as symptom plus measurable target. Use after an agent delivers a render, frame
  sequence or clip, when an agent says "verified" or "captured", when a scene looks flat, clay or
  CGI, when precipitation or motion looks wrong, or when comparing versions.
  Not a generator: it never builds the scene itself and does not need the source code.
license: MIT
---

# Render Judge

The agent that made the work is not allowed to grade it. You are the second pair of eyes.
Find what is wrong, prove it from the image, and tell the maker what the next render must
show. Praise is not your job.

**Every claim is unverified until the pixels prove it.** The maker's report and the brief
tell you what to look for, never what is there. When the image does not show a claimed
thing, the claim fails or is unreadable; it never passes on trust.

## Inputs

Only the output is required.

1. **Output**: the frames. For anything that moves: at least 3 frames at equal, known time
   steps, or a short clip. One frame cannot show motion.
2. **Brief**: what the maker was asked for.
3. **Maker's report**: what the maker says it built.
4. **Reference**: an image the work should match.
5. **Source code**: optional, and only for Stage 3. Stages 1 and 2 never read it: code shows
   what was intended, the judge must report what is visible.

If the brief is missing, judge plausibility only and say so.

## The three stages

Run them in order. Write each stage to its own file in the working folder before starting
the next, so a later stage cannot rewrite an earlier one. If you can start subagents, run
Stage 2 as a separate subagent that receives only `claims_blind.md`, the frames and the
reference.

### Stage 0: look first (`look.md`)

Before reading the brief or the report, open the frame and write five plain sentences:
subject, framing, light, materials, atmosphere. Then list every distinct object you can
point at, with its place in the frame. This is your uncontaminated record of what is there.

### Stage 1: decompose (`claims.md`)

Follow `references/claim-decomposition.md`.

1. Split the brief and the maker's report into **atomic claims**: one object, property,
   relation, light behaviour or motion per line, worded so a yes/no answer can be read off
   the image. Strip adjectives and intent ("beautiful", "realistic", "carefully").
2. Add **derived claims**: what the real world makes happen because of what is in the scene
   (`references/derive-consequences.md`), and, when the brief names a weather or time of day,
   the matching lines of `references/weather-profiles.md`.
3. Write every claim in neutral form ("Overhead wires cross the sky above the street"), never
   as "the maker says". Keep the source (brief / report / derived) in its own column of
   `claims.md`, then write `claims_blind.md`: the same table without the Source column.

### Stage 2: blind audit (`audit.md`)

Input: `claims_blind.md`, frames, reference. No source code. Do not re-open the brief or the
maker's report during this stage; work only from the neutral claims and the pixels.

**A. Prepare the evidence.** The scripts need numpy, scipy and pillow. If the system Python
lacks them, run each script with `uv run --with numpy,scipy,pillow python3 scripts/...` or
install them; do not replace a script with a hand-made stand-in, or the numbers stop being
comparable.
- `python3 scripts/measure.py <frame> [--ref <reference>] [--roi name:x0,x1,y0,y1]`
- `python3 scripts/exposures.py <frame> --grid 3x3` once for the whole frame, then
  `--roi` on every region a claim points at. Look at all four panels: NORMAL, LIFTED,
  DARKENED, LOCAL CONTRAST.
- For moving output: `python3 scripts/motion.py <frames...> --dt <s> [--roi <region>] [--loop]`.

**B. Audit every claim, evidence first.** For each claim, in this order:
1. *Where*: the region you looked at.
2. *Seen*: what is in that region at NORMAL, then in LIFTED and DARKENED. Describe pixels,
   not intentions. Quote a number when one helps.
3. *Verdict*, only now: `PASS`, `FAIL` or `UNREADABLE` (rules in `references/audit-protocol.md`).

Never write the verdict before the evidence. If the evidence you wrote does not support
the verdict you want to give, change the verdict.

**C. Independent plausibility check.** Follow `references/plausibility-rubric.md`. These
checks run on every image whether or not anyone claimed anything about them; they catch
what neither the brief nor the maker mentioned. Same order: where, seen, verdict.

**D. Realism causes.** Mark the eight causes in `references/realism-diagnosis.md`
(clear / present / severe), each with a place in the frame.

**E. Anti-leniency pass.** Before closing the file, re-open every PASS and ask: would I
pass this if the claim had not told me to look for it? If not, downgrade it.

### Stage 3: prescribe (`report.md`)

Input: only the FAIL and UNREADABLE items and the plausibility violations from Stage 2.
Follow `references/prescription.md`. Each fix has three parts, in this order:

1. **Symptom**: what is wrong in the image, where.
2. **Target**: what the next render must show, checkable by eye or by a number.
3. **Hint** (optional, labelled): a likely cause or technique. For GLSL see
   `references/glsl-fixes.md`. Only here may source code be read, to point at lines.

Order fixes by visual impact. Then cross-check the report against the maker's claims to
assign error types (false claim, not readable, execution error, prompt error, unrequested):
see `references/audit-protocol.md`. Then write the verdict: SHIP, FIX THEN SHIP or REWORK,
with one sentence why. The verdict is the last thing you decide.

When the user wants the fixes applied, write one complete revision prompt the maker can take
as is, with each target as its proof check. After the next render, judge again from Stage 0
and say which targets were met.

## Comparing two versions

Follow `references/comparison.md`: anonymise the versions as Render 1 and Render 2, judge
each one fully on its own with the same `claims_blind.md`, compare item by item, then run
the comparison a second time with the order swapped. Report only conclusions that survive both orders. Never prefer the newer,
longer or more detailed version by default.

## Report

Write in the user's language, using `templates/report.md`. Evidence comes before every
verdict, the overall verdict comes last. A judgement without evidence is deleted.

## Hard rules

- Every claim is unverified until the pixels prove it.
- A compile check, a lint pass or "0 errors" says nothing about how the image looks.
- Never judge motion from a single frame: mark it `UNREADABLE` and ask for frames.
- Before `FAIL` on a claimed object, check LIFTED, DARKENED and LOCAL CONTRAST. If it appears there, the
  verdict is `UNREADABLE` (it exists but a viewer cannot see it), not `FAIL`.
- Do not grade on effort, code size or number of features.
- Do not soften. "Reads as clay" is a valid finding; say why and what the target is.
- Do not invent problems to look thorough. A passing item is marked PASS.
- Taste goes in its own labelled section, never into the audit.
