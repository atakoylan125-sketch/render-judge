# Prescription (Stage 3)

Input: only the FAIL and UNREADABLE items and the plausibility violations from Stage 2.
Passing items get no fix.

## Shape of every fix

1. **Symptom**: what is wrong, where in the frame, in plain words.
2. **Target**: what the next render must show. Checkable by eye or by a number, so the next
   judge round can say met / not met.
3. **Hint** (optional, labelled "Hint"): the likely cause or a technique. This is the only
   place where source code may be read, to point at lines.

The target is the instruction; the hint is a suggestion. The maker may solve the target any
way it likes. This keeps the fix honest when the judge's guess about the cause is wrong.

### Examples

> **Symptom:** the four street lamps on the right glow, but the sidewalk and snow under them
> are as dark as the sidewalk between them (0.08 vs 0.08 mean luminance).
> **Target:** a warm pool of light under each lamp, at least 1.5x the luminance of the
> sidewalk between lamps, fading with distance from the pole.
> **Hint:** the lamp needs a light term with distance falloff on nearby surfaces, not only an
> emissive head. If a term exists, check the direction of its cone test and the sign of its
> attenuation.

> **Symptom:** the claimed crane right of the tower cannot be seen at normal exposure; it
> appears only in the lifted view, about 2% above sky luminance.
> **Target:** the crane reads as a separate dark silhouette against the sky at normal size,
> without brightening.

> **Symptom:** heavy snow falls, but curbs, roofs and the sidewalk carry no snow.
> **Target:** white bands on the tops of curbs, roofs and sills; the sidewalk lighter than
> the road.

## Order

Order fixes by visual impact: what a viewer notices first comes first. Plausibility violations
in light and contact usually outrank missing small objects.

## Revision prompt

When the user wants fixes applied, write one complete prompt for the maker: the fixes in
order, each with its target as the proof check, and the instruction that the next report
must say for each target where in the frame it can be seen.
