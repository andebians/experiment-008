# Rational Distances Between Two Planar Point Sets

Experiment 008, **revision 14** (22 December 2026). This repository holds the paper, a supplement, a Lean package, the
programs and their output. The supplement is that of revision 12; the Lean package and some logs are older and are marked so.

- Paper (25 pages): [note.pdf](note.pdf), [note.tex](note.tex)
- Supplement (57 pages): [supplement.pdf](supplement.pdf), [supplement.tex](supplement.tex)
- [STATEMENT-MAP.md](STATEMENT-MAP.md): where every numbered statement of revision 11 is now
- [FORMAL-COVERAGE.md](FORMAL-COVERAGE.md): what Lean checks and what it does not
- [HISTORY.md](HISTORY.md): chronology; [history/](history/): revision 11 as submitted

The mathematics, programs and texts were produced by AI systems. No human has verified the proofs.

## Claims and evidence

For a finite set A of points of the plane ("anchors") let B(A) be the set of points at rational distance from every
anchor. The lines and circles to which A is *adapted* contain all anchors except a few in special position (Definition
1.1 of the paper).

| Result | Hypotheses | Evidence |
| --- | --- | --- |
| Theorem 1.2: for at least eight anchors, classification of the curves of genus at most one on the distance surface | none; (b), collinear anchors, is known | written proof; parts of the counting and the Möbius classification in Lean |
| Theorem 1.3: seven explicit anchors with a further curve of genus one, and B(A) empty for them | none | written proof; exact programs |
| Theorem 1.4: (a) for A not collinear, a line or circle with infinitely many points of B(A) is adapted to A; (b) for at least eight anchors, every real algebraic curve contains only finitely many points of B(A) off the adapted lines and circles | none (uses Faltings) | written proof |
| Theorem 1.5: if A is not collinear and some squared distance in A is irrational, all points lie on the zero set of one real polynomial of degree two; for at least seven anchors, finiteness off the adapted lines and circles | none ((b) uses Faltings) | written proof; exact tests on examples |
| Corollary 1.6: two infinite sets A, B at rational distances lie on one line or circle up to a bounded number of points | infinitely many points of B lie on the zero set of a non-zero real polynomial, or A is not collinear and has an irrational squared distance (uses Faltings) | written proof |
| Theorem 1.7: for at least eight anchors, all but finitely many points of B(A) lie on the adapted lines and circles | Bombieri-Lang conjecture for surfaces | written proof |
| Supplement: seven anchors in detail, uniform and effective bounds, results from abc and Vojta statements | stated in each theorem | written proofs; two with a finite exact computation |

**No theorem of the paper is verified in Lean as stated.** The programs check identities, examples and finite ranges.

## Running the checks

Python 3 (standard library only; used here: 3.15.2). From the repository root:

```
./run_checks.sh /tmp/rev13-logs     # all thirteen programs, about one minute
```

Without an argument the script overwrites `logs/rev13/`. The programs are the twelve of [certxiv.json](certxiv.json),
the largest number that certXiv replays, and the random sample `pairing_search.py`; each exits with status 0 only if all its checks pass.

| Command | Expected last line | Concerns |
| --- | --- | --- |
| `python3 code/verify.py` | `39 checks, 0 failed` | identities and examples of the paper |
| `python3 code/seven_anchors.py` | `checks passed: 43, failed: 0` | Proposition S2.1, Lemma S2.2 |
| `python3 code/reduction/check_n1.py` | `all checks passed (16/16)` | Section S4 |
| `python3 code/reduction/check_n2eval.py` | `all checks passed (7/7)` | Section S4 |
| `python3 code/reduction/check_n2red.py` | `all checks passed (10/10)` | Section S4 |
| `python3 code/alltwo/pairing_check.py` | `RESULT: as expected` | pairing position, Section S6 |
| `python3 code/rev8/check_counterexamples.py` | `RESULT: all checks as expected` | Example 9.2, Remark S11.8 |
| `python3 code/rev9/check_elliptic_biquartic.py` | `RESULT: all checks passed` | Example 4.1 |
| `python3 code/rev10/check_typetwo_arith.py` | `OK: B(A) is empty for the seven anchors of the sharpness example` | Proposition S7.1 (part of the proof) |
| `python3 code/rev10/check_typetwo_subsets.py` | `OK: subset table matches` | Proposition S7.1 (part of the proof) |
| `python3 code/rev10/check_pairing44.py` | `OK: pairing checks match` | Proposition S7.2 (part of the proof) |
| `python3 code/rev10/pairing_search.py` | `OK: all 295 configurations have kernel dimension 1` | a random sample; proves nothing |
| `python3 code/rev12/check_conic_and_midpoint.py` | `RESULT: all checks passed` | Theorems 1.3(b), 1.5(a), Remark 4.4 |

"S" refers to the supplement. The directories `rev8` to `rev12` name the revision in which a program was added.
The programs are unchanged since revision 13; their output is in [logs/rev13/](logs/rev13/); the other files in `logs/` are historical
([logs/README.md](logs/README.md)). Two floating-point programs, `code/four_four_search.py` and
`code/exclusion/pair_cubic_check.py`, are not part of the checks; no proof uses them.

## Lean

[lean/](lean/) contains the package CrossDist (Lean 4.33.1, 24 modules). It was last built and checked in full on 21
December 2026, for revision 12; its sources are unchanged since 12 December 2026. See [lean/README.md](lean/README.md).

## Versions

| certXiv version | Revision | Commit |
| --- | --- | --- |
| v1 | 7 | 8def55e |
| v2 | 8 | cc5c2f5 |
| v3 | 9 | 94bf455 |
| v4 | 10 | a469d79 (twelve Python checks replayed by certXiv: TCB-2, computations only) |
| v5 | 11 | af7658e (its README and note were those of revision 10) |
| v6 | 12 | 67b069e (twelve Python checks replayed by certXiv: TCB-2, computations only) |
| v7 | 13 | 5559b11 (twelve Python checks replayed by certXiv: TCB-2, computations only) |
| v8 | 14 | this state of the repository; not replayed by certXiv when this was written |

A replay concerns only the commit it names. Record: <https://certxiv.org/abs/certxiv:2612.00060>.
Research archive with the audits of revisions 1 to 10: <https://github.com/andebians/math-experiments>.
