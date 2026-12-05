# Audit protocol (Stage 2 verdicts, Stage 3 error types)

## Stance

Every claim is presumed absent until the image shows it. The question for each line is not
"is there anything against this?" but "can I point at it?".

## Evidence first, verdict last

For every claim write, in this order:

| ID | Claim | Where I looked | Seen at NORMAL | Seen at LIFTED / DARKENED | Verdict |
|---|---|---|---|---|---|

The verdict column is filled only after the three evidence columns. If the evidence you wrote
does not support the verdict, the verdict changes, not the evidence.

Evidence is one of:
- a region in plain words plus what is seen there ("lower left curb: dark grey asphalt edge,
  no white band on top"),
- a measured number from `measure.py` or `exposures.py`, compared with another region, the
  reference or the expected value,
- a crop or exposure sheet file name.

"Looks fine" and "seems present" are not evidence.

## Verdicts

- `PASS`: you can point at it at NORMAL exposure, and it behaves as claimed.
- `FAIL`: it is not there, or it contradicts the claim, at NORMAL **and** at LIFTED **and**
  at DARKENED. A FAIL must survive all three views.
- `UNREADABLE`: one of
  - it appears only in LIFTED, DARKENED or LOCAL CONTRAST, or only when upscaled: it exists but a viewer at
    normal size cannot see it;
  - the region is too dark, too bright, too small or occluded to decide either way;
  - it is a motion claim and fewer than 3 frames were given.
  Always say what would settle it (a brighter render, a closer camera, more frames).

Rough position words ("centre", "left", "far") pass when the object is roughly there. Do not
turn a loose word into a FAIL or a false claim when the image itself is right.

Do not use UNREADABLE to avoid a decision. If the region is clearly visible and the thing is
clearly not in it, the verdict is FAIL.

## Error types (Stage 3, after the audit)

Only now compare the audit with the sources of each claim:

| Source of claim | Verdict | Error type |
|---|---|---|
| maker's report | FAIL | `false claim`: the maker said it is there; it is not. The most important finding: the maker's self-check cannot be trusted. |
| maker's report | UNREADABLE (exists in lifted/darkened) | `not readable`: technically true, visually false. |
| brief, not in report | FAIL | `execution error` |
| brief | FAIL because the brief asked for something that caused it | `prompt error` |
| derived | FAIL | `missing consequence` (often the root of the clay look) |
| — | something added that hurts the image | `unrequested` |
| any | PASS | `ok` |

## Anti-leniency checks

Before finishing Stage 2:
1. Did any PASS rely on the claim telling you where to look, rather than on what you see?
2. Did any item pass because the whole image is pretty? Judge items one by one.
3. Did you give UNREADABLE where the region is perfectly visible and simply empty? Make it FAIL.
4. Did you give FAIL without opening LIFTED and DARKENED? Open them.

## Summary line

End the audit with counts: N claims, X PASS, Y FAIL, Z UNREADABLE. In the report add the
error-type counts: false claims, not readable, execution errors, prompt errors, missing
consequences.
