# TRAZE Rev E | Omnidirectional bend review

**Full-range motion fails with the modeled fixed shaft ends and 32 mm of inextensible free shaft.** The CAD sweeps a new solid of varying length for each pose. That allows an apparently continuous shaft to appear in poses the same physical part cannot reach. This review leaves the design unchanged.

Open [Review.html](Review.html) offline to change either joint. The default sideways S is a counterexample. Comparing it to the vertical S shows why net turn alone is insufficient.

| Rear / front directions at 32° / 24° | Net turn | Shaft route | End spacing | CAD |
|---|---:|---:|---:|---|
| +Z / −Z, S | 8° | 32.00 mm | 31.59 mm | [SolidCraft](S-bend.sc) |
| +Y / −Y, S | 8° | 35.11 mm | 34.66 mm | Viewer only |
| +Y / +Y, C | 56° | 35.11 mm | 34.66 mm | [SolidCraft](Sideways.sc) |
| 225° / 315°, compound | 39.22° | 29.80 mm | 29.41 mm | [SolidCraft](Compound.sc) |

## Coverage

+X points toward the nose. Each end bends from its outward tangent toward n = (0, sin φ, cos φ) in the middle housing frame. Azimuth runs from +Z through +Y. Equal directions give a C, opposing directions an S. Each link follows a circular arc with no twist or centerline extension. The steering housing retains its baseline internal configuration.

Each nonzero angle was sampled at 0° through 359° in 1° steps. Rear angles were 8°, 16°, 24°, 32° and front angles 6°, 12°, 18°, 24°. With one straight state per end this gives 1,441 × 1,441 = 2,076,481 pairs. The sweep computes rigid separation bounds and net turn. Shaft reach depends only on the rear state.

- 684 rear states fail the straight-line reach test, affecting 985,644 pairs including 2,736 of 5,760 opposing bends.
- At 32° rear bend, 165 of 360 sampled directions fail, spanning 8° through 172°. Remaining states are unresolved.
- With θ in radians and offset p = (0, −5.569504, 0) mm, the shaft route is L = 32 − θ(p · n) mm. Its chord is L sin(θ/2)/(θ/2), with straight limit 32 mm. Any path between the same endpoints must be at least as long as the chord. In the opposite direction, −Y, the nominal route shortens to 28.89 mm. Surplus length needs somewhere to go.

## Geometry checks

Using the measured straight body boxes, the minimum projected axial separations from the middle section were 18.18 mm rear and 6.52 mm front. The two outer groups remained at least 84.35 mm apart along X. These conservative bounds exclude the connecting flexible bodies and do not measure local running clearance. For an outward depth s and transverse point p, projected separation is (R − p · n) sin θ + s cos θ. Minimum arc radii of 57.30 and 42.97 mm exceed the respective transverse bounds, keeping the end groups on their own sides throughout the angle range.

Three full STEP examples were rebuilt and reopened. OpenCascade found no cross-group overlap above 0.00001 mm³ among rear pod, bridge, middle, neck and front. Neck internals and the straight bridge profiles were also checked. Rigid internal fits were unchanged. SolidCraft import logs include small STEP edge tolerance warnings. See Native-checks.json for counts and core lengths from solid volume divided by Ø2.5 mm cross-sectional area. These three static checks supplement the analytical sweep.

## Before fabrication

Evaluate a centered drive route or a sliding torque coupling with at least 6.23 mm total ideal travel centered on straight, plus tolerances and engagement margin. The two lead routes change by up to ±7.44 and ±7.13 mm respectively, so provide strain relief and controlled slack. Recheck the revised geometry.

Bench-test both S orientations, C bends and compound bends under load through a full rotation. Measure torque, feed speed, shaft travel, wiring strain and fabric tracking. Check fabric bunching, bend limits, twisting, friction and fatigue over repeated cycles. This study cannot establish loaded performance, steering authority, or which poses a compliant prototype will actually adopt.

## Reproduction

From the extracted parent run python3 TRAZE-E/Validation/sweep.py with NumPy. Rear.csv and Front.csv contain the separate joint grids. Combined-limits.csv samples five relative directions at maximum bends. Results.json summarizes the full product. To regenerate STEP examples run python3 TRAZE-E/Validation/poses.py with cadquery-ocp-novtk 7.9.3.1.1. Then run bash Validation/solid.sh from TRAZE-E with SolidCraft installed on macOS.
