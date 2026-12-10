# Rational Distances Between Two Planar Point Sets

Standalone certXiv replay package for [Experiment 008, revision 7](https://math-experiments.bernhard.im/experiments/008/), dated 10 December 2026. The [paper](note.pdf) and its [LaTeX source](note.tex) give the certXiv submission edition of revision 7. The bibliography lists both the Zenodo record title and the deposited manuscript title for reference He1, and writes the name Erdős in Unicode in bibliography entries.

Given a finite set of anchors in the plane, which points can be at rational distance from every anchor? For seven noncollinear anchors the note studies the remaining curves of bidegree (4,4). One type is excluded, one can contribute no real point outside the anchors, and the third requires the anchors to satisfy an explicit pairing condition. The classification for larger bidegrees with seven anchors remains open. The note distinguishes its unconditional results from bounds that assume conjectures or announced statements.

## What the replay checks

The intended certXiv tier is **TCB-2 (reproducible code)**. [certxiv.json](certxiv.json) lists six Python scripts using only the standard library. Run the following commands from the repository root.

| Command | Expected result |
| --- | --- |
| `python3 code/verify.py` | 39 checks, 0 failed |
| `python3 code/seven_anchors.py` | 43 checks passed, 0 failed |
| `python3 code/reduction/check_n1.py` | 16/16 polynomial checks passed |
| `python3 code/reduction/check_n2eval.py` | 7/7 polynomial checks passed |
| `python3 code/reduction/check_n2red.py` | 10/10 polynomial checks passed |
| `python3 code/alltwo/pairing_check.py` | One of the 105 pairings holds for each example in Example 4.28. None holds for the control. |

These checks reproduce exact calculations and examples. The general implication from the existence of a type-II curve to the pairing condition uses the geometric proof in the manuscript. Sections 4.4 and 4.5 have written proofs. A [separate Lean project](https://github.com/andebians/math-experiments/tree/e585e9859b379c5efebaed04952857eb24bafac3b2520c147ff9cccdc72db29d/experiments/008/lean) verifies selected results. The manuscript describes the formalization and its use of AI. The geometric main theorem has no Lean proof in the package, and the work has not received human expert review.

## Provenance

The original manuscript and Python sources were copied from [the pinned research repository](https://github.com/andebians/math-experiments/tree/e585e9859b379c5efebaed04952857eb24bafac3b2520c147ff9cccdc72db29d/experiments/008) and checked against its SHA256SUMS. That repository includes the research notes, audit, comparison with prior work, and Lean verification logs.
