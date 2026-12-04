# Blind test: does the agent's report match the frame?

An agent built a rainy night Toronto street with a streetcar and the CN Tower as one GLSL
shader, then wrote a report of what it had built. render-judge was then run on it in a
separate folder and a separate session.

The judge had only three things: the render ([render.jpg](render.jpg)), the brief
([brief.txt](brief.txt)) and the agent's own report ([agent_report.txt](agent_report.txt)).
It had no access to the agent's project or code. The reference photo was a stock image and is
not included here.

In this test the scene was built in Antigravity with Gemini, and the judge was run by a
separate Gemini session. The method, not a different model, made the difference: the same
kind of model, looking at its own kind of work with the judge's questions, found what the
building session had missed.

## Result

> 31 items: 10 ok, 2 execution errors, **11 false claims**, 7 not readable, 1 prompt error,
> 0 unrequested.

A false claim means the agent's report said a feature was there, and the frame does not show
it. Every false claim and every "not readable" was checked in the same crop at normal,
brightened and darkened exposure, so a feature hidden by glare or darkness is not counted as
missing. Features that may exist but cannot be seen at normal size are counted separately as
"not readable" (7 of them).

![Two of the false claims](claims_card.png)

Two of the eleven:

- **Item 9.** Report: *"diagonal hanging overhead wires"*. Frame: the streetcar's pantograph
  reaches into empty sky; no wire at any exposure
  ([crops/15_sky_wires_pantograph_zoom.jpg](crops/15_sky_wires_pantograph_zoom.jpg)).
- **Item 18.** Report: *"analytic 3D parallax cabin interior (receding dark ceiling with LED
  light strips, far-side windows opening to the night street, seats, yellow handrails, and
  passengers…)"*. Frame at 3x zoom: handrail lines and blob-shaped passengers on a flat beige
  gradient; no ceiling, no seats, no far-side windows
  ([crops/14_windows_interior_zoom.jpg](crops/14_windows_interior_zoom.jpg)).

The full report (in Turkish) lists all 31 items with evidence:
[judge_report.tr.md](judge_report.tr.md). The false claims are items 3, 9, 10, 12, 13, 16,
17, 18, 21, 22 and 29.

## Why this matters

The agent was not lying on purpose. It most likely wrote code for each feature. What it could
not do was look at the frame the way a viewer does. An agent checks that a feature exists in
the code; the judge checks that a viewer can see it.

## An earlier mistake, kept on record

Before the judge existed as a skill, an informal audit of the first version of this scene
listed 5 false claims. Re-checked with crops, most of them were in the frame but could not be
read ([../cn-tower/report_v1_correction.md](../cn-tower/report_v1_correction.md)). That is why
the judge has a separate "not readable" category and the brightened/darkened crop rule. The
blind test above was run with those rules in place.

## Files

```
render.jpg            the judged render
brief.txt             what the agent was asked to build
agent_report.txt      what the agent said it built
judge_report.tr.md    the judge's full report (Turkish)
crops/                every crop the judge used, each at normal, brightened and darkened exposure
claims_card.png       two false claims side by side with the frame
```
