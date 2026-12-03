# Audit protocol: brief vs output vs claim

## 1. Split the brief into checkable items

Turn every request into a sentence that can be answered yes or no by looking at the image.

| Brief says | Checkable item |
|---|---|
| "The lighthouse must be clearly visible" | Tower, lantern room and gallery can each be pointed at as separate shapes |
| "Car seen from a 3/4 angle" | Its long edges converge toward a vanishing point; it is not parallel to the frame edges |
| "Each layer hazier than the one in front" | Far layers have lower contrast and a cooler/lighter tint than near layers |
| "Realistic materials" | Split into: roughness varies, edges catch light, surfaces carry wear |

Vague items ("cinematic", "beautiful") cannot be audited. List them under "not checkable"
and judge them in the realism section instead.

## 2. Fill the table

For each item:

- **Requested**: Yes / Partly / No. "Partly" when the brief asked for it weakly or asked
  for something that works against it.
- **Delivered**: Yes / Partly / No / Unsure, with evidence.
- **Claimed**: what the maker's report says about this item, quoted briefly.
- **Error type**:
  - `ok`: requested and delivered.
  - `prompt error`: the brief did not ask for it, or asked for something that caused the problem.
  - `execution error`: requested, not delivered, and the maker did not claim it.
  - `false claim`: not delivered, but the maker's report says it was. This is the most
    important finding, because it means the maker's self-check cannot be trusted.
  - `not readable`: the feature exists (it shows up in a crop, a brightened or darkened view,
    or a debug view) but a viewer cannot see it at normal size and exposure. The maker's
    claim is technically true and visually false. Common with code-built 3D, because agents
    check that a feature exists in the code, not that a viewer perceives it.
  - `unrequested`: the maker added something the brief did not ask for that hurts the image.

Before marking `false claim`, crop the region and look at it brightened and darkened.
If the feature appears in either, it is `not readable`, not `false claim`. A false claim
must survive this check.

## 3. Evidence rules

Evidence is one of:
- a frame region in plain words plus what is seen there,
- a measured number from `measure.py`, compared to the reference or to another version,
- a crop or debug view.

"Looks off" is not evidence. "Upper left: the lantern room blends into the glow; edge
sharpness 0.09 vs 0.14 in the reference" is.

## 4. Anti-leniency checks

Before finishing, ask:
1. Did I mark anything "delivered" only because the maker's report said so? Re-check it.
2. Did any item get a pass because the image is pretty overall? Judge items one by one.
3. Is the count of passes suspiciously high for an image the user called bad? Look again.
4. When comparing two versions, did I prefer the newer one by default? Argue the other side once.

## 5. Summary line

End the audit with counts: N items, X ok, Y execution errors, Z false claims, W prompt errors.
