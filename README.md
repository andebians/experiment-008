# Rational Distances Between Two Planar Point Sets

This repository contains the manuscript and computational checks for [Experiment 008, revision 10](https://math-experiments.bernhard.im/experiments/008/), dated 12 December 2026. certXiv published revision 10 as [certxiv:2612.00060v4](https://certxiv.org/abs/certxiv:2612.00060v4) on 14 December 2026. [Paper](note.pdf) · [LaTeX](note.tex). Earlier versions used revisions 7, 8 and 9 respectively (commits 8def55e, cc5c2f5 and 94bf455). AI systems generated the mathematics under human direction. Independent human review remains outstanding.

Given a finite set A of anchors in the plane, which points are at rational distance from every anchor? For at least eight anchors the note classifies the curves of geometric genus at most one on the distance surface: they lie over the lines and circles to which A is adapted. From this it derives unconditional finiteness on every real algebraic curve outside these lines and circles (with Faltings's theorem), and conditional statements under the Bombieri–Lang conjecture and under Lean statements announced without proof in December 2026, which are used only as hypotheses. For seven anchors it gives a partial result and an example, proposed by the AI review of version 2, which shows that the classification fails for some seven anchors, so that eight cannot be lowered. The note separates its unconditional results from those that assume conjectures or announced statements.

## Changes in version 4

Section 11 distinguishes two kinds of results.

- If a finite set of anchors is not collinear and two anchors have irrational squared distance, the common rational-distance set lies on a real conic or has at most four points. Theorem 11.10 gives a finiteness result off the adapted locus for seven or more anchors under this condition. Proposition 11.11 proves that Example 4.42 has no common rational-distance point.
- The additional height and uniformity bounds depend on the specified results of the unrefereed OpenAI manuscripts on abc and Vojta's conjecture. Every point returned by the procedure in Theorem 11.7 is valid. The guarantees of completeness and termination depend on additional assumptions.

The four additional scripts check specific arithmetic and pairing computations. The final search uses a fixed seed and supplies experimental evidence only.

## Changes from version 2 to version 3

Revision 9 answers the AI review of version 2. That review claimed, each with an outline of a proof, that of the two types of curves of bidegree (4, 4) that Subsection 4.5 had left open, type I does not occur and type II occurs. The main agent checked both claims and wrote out the proofs; a further AI instance with a separate context checked both claims independently, with programs of its own in exact arithmetic. Both claims are correct. The note now proves them, with credit to the review, and draws the consequence: for the seven anchors of Example 4.42, which are not on a line, the distance surface contains a curve of genus one that lies over no line or circle, so Theorem 1.2(a) does not hold for them and the number eight in it cannot be lowered (Corollary 4.43). No statement of a theorem, proposition, lemma or corollary of revision 8 and no number changed; the new statements follow Remark 4.39.

| Point of the review | Change in revision 9 |
| --- | --- |
| Type I does not occur: a pencil of curves of arithmetic genus one on the blow-up of P¹ × P¹ at the eight marked points, and a bisection with three branch values | Proposition 4.40(a), with a complete proof; Remark 4.41 (a Halphen pencil of index two); Proposition 4.40(b), observed when the claims were checked: a curve of type II is invariant under the involution ι |
| Type II occurs: the curve z⁴ + w⁴ + g(zw) = 0 with g(t) = √3(t⁴ − 1) − 4√2(t³ − t) | Example 4.42, with a proof by hand; Corollary 4.43 |
| The abstract and the open problems give an incorrect account of what remains open for seven anchors | brought up to date, with the other passages that the two results make out of date (listed in Section 1.11 of the note) |
| Section 1.4 gives the wrong intuition about ramification, and calls the affine surface X_A a cover of P¹ × P¹ | both corrected; the sentence on ramification was in fact false as written |
| Sections 1.3 and 1.5 describe the condition of the preprint [He1] differently | Section 1.5 corrected |
| The metadata of version 2 count six Python checks, the repository seven | version 3 listed eight |
| What the pairing program tests; no program verifies the general classification; the Lean development leaves the geometric input outside its kernel-checked deduction | as Section 8 of the note says; no change of the text |
| Some priority distinctions still require primary-source evidence; registry records identify some cited works only at abstract level or match other works | as for version 1; no change of the text |
| The chronology of the revisions makes the current results harder to locate | no restructuring; the abstract, the paragraph after Theorem 1.2 and the first item of Section 9 state the current results |

A further fresh instance of Claude Opus 5.5 with a separate context reviewed the draft of revision 9. It derived every step of the new proofs again, checked the example with programs of its own in exact arithmetic and found no false step; it found an error of attribution (part (b) of Proposition 4.40 had been ascribed to the certXiv review), two gaps in the proof of Corollary 4.43 (one of them closed in the meantime) and twelve points of wording, all taken into account. The changes made after this review were checked by the main agent only. All findings and what was done are listed in Section 16 of the audit in the research repository.

The polynomial identities used in Example 4.42 are checked in exact arithmetic, and its other assertions numerically, by `code/rev9/check_elliptic_biquartic.py`, which is part of the replay. The proofs in the note do not use it.

## Changes from version 1 to version 2

Revision 8 answers the AI review of version 1. Three sentences were false as written and two passages were imprecise; all five are corrected (Section 1.10 of the note). No statement of a theorem, proposition, lemma or corollary and no number changed; of the remarks only Remark 5.4 changed.

| Point of the review | Change in revision 8 |
| --- | --- |
| Remark 5.4: the account of González-Jiménez and Xarles omits that the block of N consecutive integers is symmetric about the axis | rewritten with the condition f(r) = f(r + N − 1) of their Theorem 1 |
| Section 1.3: finiteness for three points and a line needs the three points off the line | corrected, with the counterexample of the review: (1, 0), (0, 7), (0, 24) and the x-axis |
| Section 9, "Constants": the extension to fields of degree at most eight needs a fixed field | corrected, with the counterexample of the review: the anchors (j, 0), j = 0, …, 4, and (0, k), k = 1, 2, 3 |
| Section 1.3: "determines the curve" in the comparison with Pasten (2017), Theorem 1.7 | reworded: the note determines the plane curves over which the curves of genus at most one lie, not the curve P = 0 of Pasten's proof |
| Abstract: the consequences do not restate that A has at least eight points; the description of adapted sets | the consequences now state that A has at least eight points; adapted sets described as in Definition 1.1 |
| `code/seven_anchors.py`: the docstring claimed more Lean coverage than the note | the docstring now states what the Lean module proves and from which hypotheses; the output is unchanged |
| The repository contained no logs and not all programs | `logs/` and the two further programs added (below); the Lean package is described below |

A further AI review of the draft of revision 8, before publication, found that the sentence of the abstract on computability lacked the hypothesis of at least eight anchors (as in version 1); it was added. It also noted that the rendering of the source on certXiv showed TeX accent commands verbatim; they are replaced by Unicode letters, and the compiled PDF is unchanged. All findings and what was done are listed in Section 15 of the audit in the research repository.

The two counterexamples are checked in exact arithmetic by `code/rev8/check_counterexamples.py`, which is part of the replay.

## What the replay checks

All 12 Python checks passed in the certXiv sandbox at commit [a469d7968a](https://github.com/andebians/experiment-008/tree/a469d7968a4d5ec283e4cfc3bcb61fbd97ce565b) (job `job-bbf50662d88a`), earning **TCB-2 (Reproducible Compute)**. The replay covers the computations only. [certxiv.json](certxiv.json) lists twelve Python scripts that use only the standard library. Run them from the repository root.

| Command | Expected last line or result |
| --- | --- |
| `python3 code/verify.py` | `39 checks, 0 failed` |
| `python3 code/seven_anchors.py` | `checks passed: 43, failed: 0` |
| `python3 code/reduction/check_n1.py` | `all checks passed (16/16)` |
| `python3 code/reduction/check_n2eval.py` | `all checks passed (7/7)` |
| `python3 code/reduction/check_n2red.py` | `all checks passed (10/10)` |
| `python3 code/alltwo/pairing_check.py` | `RESULT: as expected` (one of the 105 pairings holds for each configuration of Example 4.28, none for the control) |
| `python3 code/rev8/check_counterexamples.py` | `RESULT: all checks as expected` |
| `python3 code/rev9/check_elliptic_biquartic.py` | `RESULT: all checks passed` |
| `python3 code/rev10/check_typetwo_arith.py` | Emptiness check for Example 4.42 |
| `python3 code/rev10/check_typetwo_subsets.py` | Subset table |
| `python3 code/rev10/check_pairing44.py` | Pairing calculations |
| `python3 code/rev10/pairing_search.py` | One-dimensional kernel in 295 sampled configurations |

These checks reproduce exact calculations and examples. They do not prove the theorems: the proofs are the conventional proofs of the note. Each script exits with status 0 only if all its checks pass. The output of the final runs is in [logs/](logs/).

## Further programs and logs (not replayed)

- `code/four_four_search.py`: the numerical search of Subsection 4.2 (floating point, evidence only; about ten minutes per seed, beyond the replay time limit). Run `python3 code/four_four_search.py SEED 70` for SEED = 11 to 16; output in `logs/four_four_search.log`.
- `code/exclusion/pair_cubic_check.py`: a floating-point check of the relations used in Subsection 4.4, on examples. It proves nothing and the proof does not use it; output in `logs/pair_cubic_check.log`.

## Lean

The [CrossDist package](https://github.com/andebians/math-experiments/tree/a887ad814be4acadda7f22068a575f59b781d55847343597af9dd29df956d740/experiments/008/lean) has 24 modules. The new module Rev10Identities proves three elementary identities. The geometric classification and the theorems of Section 11 are outside the Lean verification. This Python replay does not run Lean.

## Provenance

The [research archive](https://github.com/andebians/math-experiments/tree/a887ad814be4acadda7f22068a575f59b781d55847343597af9dd29df956d740/experiments/008) includes the checksums, audit and proof map. The manuscript, Python sources and logs here match the corresponding files in that revision.
