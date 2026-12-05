# Claim decomposition (Stage 1)

Holistic judging forgives missing parts when the overall picture looks plausible. So the
brief and the maker's report are broken into small claims that can each be answered by
looking at one region of the image.

## Rules

1. **One thing per claim.** "A lit streetcar with pantograph on wires" becomes three claims:
   a streetcar is present; its windows are lit; a pantograph on its roof touches an overhead wire.
2. **Visible, not intended.** Rewrite every claim as something a viewer would see.
   "Physically based snow" is not checkable; "snow lies on the tops of horizontal surfaces
   (curbs, roofs, sills) and not on vertical walls" is.
3. **No adjectives of quality.** Drop "beautiful", "realistic", "cinematic", "carefully",
   "detailed". If a quality word hides a real requirement, write that requirement instead.
4. **Neutral wording.** Write "Overhead wires cross the sky above the street", never
   "The maker added overhead wires". Stage 2 must not know who made the claim.
5. **Light claims get two halves.** A light source is checked twice: the source itself is
   visible (lamp head, glow), and the light lands somewhere (a lit patch on the ground, wall,
   snow or object near it). Write both, even if only the first was claimed.
6. **Relations are claims too.** On top of, behind, touching, casting a shadow on, reflected in.
7. **Motion claims need frames.** "Snow falls" is a motion claim: with one frame it will be
   UNREADABLE; still write it.
8. **Rough positions stay rough.** "In the centre", "on the left", "in the distance" are
   approximate. Write them with a tolerance ("between 30% and 70% of the width"). A position
   claim fails only when the object is clearly on the other side or missing, never because it
   sits a little off the exact word.
9. **Vague items** that cannot be made checkable go in a separate "not checkable" list and are
   judged in the realism causes instead.

## Derived claims

After the brief and the report, add what must follow from what is in the scene:
- every light source must light the surfaces near it;
- every object must touch, rest on or be held by something (contact, shadow);
- every precipitation or weather must leave its marks (`references/weather-profiles.md`);
- every moving thing must have consequences (`references/derive-consequences.md`).

Mark these as source `derived`. They are checked exactly like the others.

## Output format (`claims.md`)

| ID | Claim (neutral, checkable) | Region to look at | Source |
|---|---|---|---|
| C1 | A streetcar stands in the center of the street | center, lower half | brief |
| C2 | Its front windows are lit | center, streetcar front | report |
| C3 | The ground under each street lamp is brighter than the ground between lamps | sidewalk below each lamp | derived |

Then write `claims_blind.md`: the same table with the Source column removed. Stage 2 reads
only that file, so it cannot tell which claims came from the maker.
