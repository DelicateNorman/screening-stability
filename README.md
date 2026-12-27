# How much does screening favor a disk?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each including equal supervision and computing resources).

[28-page note](proof.pdf) · [Source](proof.md) · [Audit](log.md) · [Selected records](development.jsonl)

For a convex plate of perimeter 2π, is the derivative of the disk's capacitance advantage with respect to inverse screening length at least **32/(3π²) times the area deficit**? This remains open here. The sign comparison was previously resolved in [Physics Commons review](https://github.com/OpenRSI-Foundation/physics-commons/issues/8541#issuecomment-8093703270).

- Sections 3–15 give a positive linear bound with an unspecified universal constant, with uniform estimates at weak and strong screening.
- Sections 16–23 explain the candidate constant using disk chords, deformation of the equilibrium measure and all near-circular angular modes. The zero-screening limit is established for ellipses.
- Sections 24–27 show how to certify a strict violation and distinguish interval bounds from floating estimates.

## Reproduce

Tested with Python 3.12.3 and assertions enabled. [modes.py](modes.py) uses only the standard library. [compare.py](compare.py) needs python-flint 0.9.0. [controls.py](controls.py) also uses mpmath 1.3.0. [probe.py](probe.py) is optional, using NumPy 2.5.5 and SciPy 1.18.1.

~~~sh
python3 -B modes.py
python3 -B compare.py sample.json
python3 -B controls.py
OPENBLAS_NUM_THREADS=1 python3 -B probe.py
~~~

Expected: 22 rational moment checks, an ellipse series through order 100, normalized excess over 0.35 on the thin rectangle, and 13 malformed inputs rejected. The probe estimates no violation in its sample. It cannot prove an inequality. The mathematical arguments need review.

## A proposed counterexample

Use a JSON object as in [sample.json](sample.json). Use quoted rational strings except for integer mesh and bits. Supply positive inverse screening k, strictly convex corner order (vertices counterclockwise, no collinear or repeated corners), and nonempty plate and disk charge lists. Each patch row gives left, right, bottom, top and positive **total** mass, uniformly spread. Polygon patches must be inside. The disk is centered at the origin with radius perimeter/(2π); its upper derivative bound allows external charges. The program only uses its charge lower bound if all patches are verified strictly interior. Mesh is the subdivision count per axis; bits is the ball precision. The reported excess is Eq. (7), with areas and derivative normalized before comparison. Only a strictly negative **upper** expression certifies a violation. If the bounds overlap zero, improve the charge approximation and refine patches, mesh and precision.

The interval routine and sample adapt our [earlier sign checker](https://github.com/DelicateNorman/screened-plate-capacitance/tree/2937f307bd61ac549341b6834e424037c38a4d4c). The new target subtracts the proposed area term and the disk has an additional analytic lower bound.

PDF: Pandoc, pdflatex, A4, 12 pt newtxtext, 1.15 inch margins and [layout.tex](layout.tex). OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature, mathematical analysis, programming, testing and writing.

Original text and data [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), code [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
