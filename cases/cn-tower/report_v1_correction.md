# Correction: first-version audit

An earlier, informal audit of render v1 (made before the judge existed as a skill) listed
5 false claims. Re-checked with crops, brightened and darkened views, it does not hold:

| Maker's claim (v1) | Re-check | Correct label |
|---|---|---|
| Streetcar "receding to the right" | Body height shrinks about 12% across the measured span; edges slope 2 to 4 degrees. It does recede, far less than the reference. | execution error (weak perspective), not a false claim |
| CN Tower pod, radome, SkyPod, antenna "emerging above the mist" | Contrast-boosted crop shows shaft, SkyPod, main pod and antenna. At normal exposure the pod is a glow and the rest is a ghost. | not readable |
| Faint cool tower reflection on the road | A cooler band is present under the tower in a crop. | ok (weak) |
| Layers "progressively hazier" | Near/far contrast 0.98 vs 1.55 in the reference; mid buildings are dark silhouettes. | execution error |

Lesson that went into the audit protocol: an agent's claim about code-built 3D is usually
true in the code. The failure is that a viewer cannot see it. "Not readable" is now its own
error type, and a false claim must survive a brightened and darkened crop.
