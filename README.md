# render-judge

An independent judge for generated visual work. Drop it into your coding or creative agent,
and after the agent delivers a shader, a 3D render, an AI image or a video frame, the judge:

1. **Audits the brief**: what was requested, what was delivered, and what the agent *claimed*
   it delivered. Separates prompt errors, execution errors and **false claims**.
2. **Diagnoses the fake look**: seven causes of the "clay" / "CGI" look (light, materials,
   micro detail, proportion, camera, atmosphere, color), each located in the frame.
3. **Prescribes fixes** in order of impact, specific enough for the agent to apply,
   with a check to look for in the next render.
4. **Compares versions** item by item.

It never generates the image. The agent that made the work does not grade it.

## Why

Agents verify that code compiles, not that the image looks right. In the test case in
`cases/cn-tower`, the generating agent reported "0 errors, 0 warnings, visually verified"
twice. In the second version the judge found 2 claimed features that are not in the frame
at all, and 2 that exist only if you brighten or darken a crop (see
`cases/cn-tower/proof_v2_claims.png`). The pattern: agents check that a feature exists in
the code, not that a viewer can see it.

## Install

Copy `skills/render-judge` into your agent's skills folder:

| Agent | Folder |
|---|---|
| Claude Code | `~/.claude/skills/` or `.claude/skills/` in the project |
| Cursor | `~/.cursor/skills/` |
| Codex | `~/.agents/skills/` |
| Antigravity / others | point the agent at `skills/render-judge/SKILL.md` |

The measurement script needs Python 3 with `numpy`, `scipy` and `pillow`.

## Use

Ask your agent, after it renders:

> Judge this render with render-judge. Brief: `<prompt>`. Your own report: `<report>`.
> Reference: `<photo>`.

Or measure directly:

```
python3 skills/render-judge/scripts/measure.py render.png --ref reference.png \
  --roi hero:0.40,0.50,0.00,0.40
```

## What is inside

```
skills/render-judge/
  SKILL.md                         workflow and hard rules
  references/audit-protocol.md     brief / delivered / claimed audit, evidence rules
  references/realism-diagnosis.md  seven causes of the fake look, symptoms, severity
  references/glsl-fixes.md         fixes per cause for GLSL shaders
  scripts/measure.py               tone, detail, edges, depth, line direction, regions
  templates/report.md              report format
cases/cn-tower/                    first test case: two shader versions and judge reports
```

## Limits

- Measurements are proxies. They support the judge's eyes and can mislead (for example, a bright light inside the
  "far" region inflates its contrast). The judge must say when a number is unreliable.
- A vision model can be lenient. The audit protocol forces evidence and anti-leniency checks,
  which reduces this but does not remove it. Calibrate by scoring a few results yourself.
- The first domain pack is GLSL. Fixes for other tools (Blender, image models, video models)
  are not written yet.

## Credits

GLSL fix names refer to the library in [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills).

## License

MIT
