# render-judge

An independent judge for agent-built 3D worlds: shaders, Blender, Three.js, Unity or Unreal
scenes, as stills or moving clips. The goal is a world that moves and behaves like the real
one. Add it to your coding agent, and after the agent renders, the judge:

1. **Checks physics and motion**: does precipitation fall and travel, is wind shared, does
   light touch the surfaces near it, do reflections sit under their sources, do near things
   shift more than far things, does the loop jump? Measured across frames, not guessed from one.
   For rain, snow, fog, night city, overcast and sunset scenes it checks what must be true in
   the real world (snow settles on surfaces that face up, wet asphalt reflects lights as
   vertical streaks, fog contrast falls off with distance, and so on). Beyond fixed lists, it
   derives consequences from whatever is in your scene: a passing lit train must throw moving
   light on the platform and puddles, heavy rain must mean dense streaks and ringed puddles.
2. **Audits the brief**: what was requested, what was delivered, and what the agent *claimed*
   it delivered. Separates prompt errors, execution errors, false claims, and features that
   exist in the code but cannot be seen.
3. **Diagnoses the clay look**: eight causes (light, materials, micro detail, proportion,
   camera, atmosphere, color, motion), each located in the frame.
4. **Prescribes fixes** as a revision prompt the building agent can apply, with a check for
   each fix, then judges the next render again.

It never builds the scene. The agent that made the work does not grade it.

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

For motion, give it at least 3 frames at equal time steps:

```
python3 skills/render-judge/scripts/motion.py f0.png f1.png f2.png f3.png --dt 0.033 \
  --roi 0,1,0,0.4 --loop
```

Or measure a still directly:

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
  references/physics-checklist.md gravity, wind, light, reflections, parallax, loops, with real values
  references/weather-profiles.md  rain, snow, fog, night city, overcast, sunset: what must be true
  references/derive-consequences.md  derive what must follow from each light, mover and weather in the scene
  scripts/measure.py               tone, detail, edges, depth, line direction, regions
  scripts/motion.py                particle travel vs jitter, speed, direction, flicker, loop seam
  templates/report.md              report format
cases/cn-tower/                    first test case: two shader versions and judge reports
```

## Limits

- Measurements are proxies. They support the judge's eyes and can mislead (for example, a bright light inside the
  "far" region inflates its contrast). The judge must say when a number is unreliable.
- A vision model can be lenient. The audit protocol forces evidence and anti-leniency checks,
  which reduces this but does not remove it. Calibrate by scoring a few results yourself.
- Motion is measured from a few frames: it detects whether particles travel or jitter, their
  speed and direction, flicker and loop seams. It does not track individual objects.
- The first domain pack is GLSL. Fixes for other tools (Blender, image models, video models)
  are not written yet.

## Credits

GLSL fix names refer to the library in [gokayfem/shader-skills](https://github.com/gokayfem/shader-skills).

## License

MIT
