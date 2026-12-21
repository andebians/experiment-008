# Statement map: revision 11 (certxiv:2612.00060v5) to revision 12

All 94 numbered statements of the submitted version 5 (internal revision 11), in order.
Numbers in the first and fourth columns are those of revision 11. Destinations: M = main paper
`note.tex` (Theorem M1.2 is Theorem 1.2 there), S = supplement `supplement.tex` (Lemma S4.1 is
Lemma 4.1 there). The dependency column lists the numbered statements that are cited in the
statement or in its proof; it was extracted from the source, so it contains comparisons as well
as logical dependencies. "Superseded" and "vacuous" do not mean false.

No statement was dropped because it was found false. Four items of revision 11 no longer appear as
such: 4.32, 4.33, 4.39 (reasons below) and 11.14 (merged). The full text of revision 11 is kept in
`history/`.

| Rev. 11 | Kind | Status | Cites | Now | Remarks |
| --- | --- | --- | --- | --- | --- |
| 1.1 | definition | final | - | M1.1 | unchanged |
| 1.2 | theorem | final | 3.1, 4.1, 4.5, 4.6, 4.7 | M1.2 | unchanged; (b) is known (Vojta, Pasten) |
| 1.3 | theorem | final | 1.2, 2.1, 6.4 | M1.4 | unchanged; uses Faltings |
| 1.4 | corollary | final | - | M1.6(i) | merged with Cor. 11.14 as hypotheses (i), (ii) |
| 1.5 | theorem | conditional (BL) | 1.3, 1.4, 2.1, 3.2, 5.1, 6.1 | M1.7 | unchanged; relation to the released formal proof added (Prop. M8.1) |
| 1.6 | theorem | conditional UL(C) | 1.2, 2.2, 3.1, 6.1, 6.3, 6.4 | S8.1 | unchanged |
| 1.7 | theorem | conditional (GO), (MP) | - | S9.1 | unchanged |
| 2.1 | lemma | final | - | M2.1 | unchanged |
| 2.2 | lemma | conditional UL(C) | - | S8.2 | unchanged |
| 2.3 | lemma | final | 3.2, 5.1 | S8.3 | comparison with the formal definitions |
| 2.4 | proposition | final | 2.2 | S8.4 | implication from the formal statement; proofs of that statement released 12 Dec 2026 |
| 3.1 | lemma | final | - | M2.2 | unchanged |
| 3.2 | proposition | final | - | M2.3 | unchanged |
| 4.1 | lemma | final | - | M3.1 | unchanged |
| 4.2 | lemma | final | - | M3.2 | unchanged |
| 4.3 | lemma | final | 4.2 | M3.3 | unchanged |
| 4.4 | lemma | final | - | M3.4 | unchanged |
| 4.5 | proposition | final | 4.1, 4.2, 4.3, 4.4 | M3.5 | extended: (i) no maximum 2 for n >= 7, (ii) the old statement, (iii) old Prop. 4.8(i) for n = 7 |
| 4.6 | lemma | final | - | M3.6 | unchanged |
| 4.7 | proposition | final | 4.1, 4.6 | M3.7 | unchanged |
| 4.8 | proposition | final | 4.3, 4.4, 4.5 | S2.1, M3.5(iii) | part (i) moved to Prop. M3.5(iii); no longer needed for a main theorem |
| 4.9 | lemma | final | - | S2.2 | unchanged |
| 4.10 | proposition | final | 4.8, 4.9 | S2.3 | unchanged |
| 4.11 | theorem | final | 1.2, 3.1, 4.1, 4.6, 4.7, 4.8, 4.10 | S2.4 | unchanged; no longer needed for Theorem 11.10(b) |
| 4.12 | lemma | final | - | S3.1 | unchanged |
| 4.13 | proposition | final (a hypothetical type) | 4.1, 4.2, 4.3, 4.4, 4.8, 4.12 | S3.2 | structure of a type that does not occur; used in the exclusion |
| 4.14 | proposition | final (a hypothetical type) | 4.1, 4.8, 4.12, 4.13 | S3.3 | as above |
| 4.15 | lemma | superseded | - | S4.1 | algebraic reduction; replaced by Theorem 4.22 as a means of exclusion, correct and kept |
| 4.16 | lemma | superseded | 4.14, 4.15 | S4.2 | as 4.15 |
| 4.17 | lemma | superseded | - | S4.3 | as 4.15 |
| 4.18 | lemma | superseded | 4.15, 4.17 | S4.4 | as 4.15 |
| 4.19 | corollary | superseded, vacuous | 4.13, 4.14, 4.15, 4.16, 4.17, 4.18 | S4.5 | the conditions cannot be satisfied (Cor. 4.23(b)); kept as an equivalence |
| 4.20 | remark | open question | 4.19, 4.22, 4.23 | S4.6 | shortened |
| 4.21 | lemma | final | - | S5.1 | unchanged |
| 4.22 | theorem | final | 4.14, 4.16, 4.21 | S5.2 | unchanged |
| 4.23 | corollary | final | 4.13, 4.14, 4.19, 4.22 | S5.3 | unchanged |
| 4.24 | theorem | final | 3.1, 4.8, 4.11, 4.23, 4.25, 4.30, 4.31, 4.35, 4.37 | S6.1 | (a) replaced by the stronger statement "not type I" (Prop. 4.40(a)); (c) now "no such curve" |
| 4.25 | definition | final | - | S6.2 | unchanged |
| 4.26 | remark | final | - | S6.3 | unchanged |
| 4.27 | lemma | final | - | S6.4 | unchanged |
| 4.28 | example | final | 4.24, 11.12 | S6.5 | unchanged |
| 4.29 | lemma | final (a hypothetical type) | 4.3, 4.8, 4.21 | S6.6 | used in the exclusion of type I |
| 4.30 | proposition | final (a hypothetical type) | 4.13, 4.29 | S6.7 | used in the exclusion of type I |
| 4.31 | corollary | vacuous | 4.13, 4.30 | S6.8 | kept only because the proof of 4.40(a) refers to its argument |
| 4.32 | proposition | vacuous | 4.21, 4.29, 4.30 | history only | DROPPED: describes curves of type I, which do not exist by Prop. 4.40(a); used nowhere. Text in history/revision-11.tex |
| 4.33 | remark | vacuous | 4.32, 4.40 | history only | DROPPED: comment on 4.32 |
| 4.34 | lemma | final | 4.3, 4.29 | S6.9 | unchanged |
| 4.35 | lemma | final | - | S6.10 | unchanged |
| 4.36 | lemma | final | 4.34, 4.35 | S6.11 | unchanged |
| 4.37 | proposition | final | 4.35, 4.36 | S6.12 | unchanged |
| 4.38 | remark | final | 4.24, 4.35, 4.36, 4.37 | S6.13 | unchanged |
| 4.39 | remark | historical, open question | 4.24, 4.40, 11.12 | history only | DROPPED as a remark; its open question is item 1 of Section S14 |
| 4.40 | proposition | final | 4.13, 4.29, 4.30, 4.31, 4.34 | S6.14 | unchanged |
| 4.41 | remark | final | - | S6.15 | unchanged |
| 4.42 | example | final | 4.1, 4.12, 4.24 | M4.1, S6.17 | (i)-(iii) in the main paper; (iv), (v) are Prop. S6.17 |
| 4.43 | corollary | final | 1.2, 3.1, 4.24, 4.40 | M1.3(a), M4.2, S6.16 | (a) is Theorem S6.1(c); (b) for A itself is Theorem M1.3(a), for subsets Remark M4.2 and S6.16(b) |
| 5.1 | proposition | final | 3.2 | M5.1 | unchanged |
| 5.2 | proposition | final | 4.1 | M5.2 | known (Vojta, Pasten); own proof |
| 5.3 | remark | final | 4.5, 5.2 | M5.3 | shortened |
| 5.4 | remark | final | 4.1, 5.2 | M5.4 | unchanged |
| 6.1 | lemma | final | - | M6.1 | examples of old Remark 6.2 added after it |
| 6.2 | remark | final | 1.6, 6.3 | M6 (after 6.1), S8.7 | examples to M6, consequence for UL constants to S8.7 |
| 6.3 | lemma | final | - | S8.5 | needed only for uniform bounds |
| 6.4 | lemma | final; second half conditional UL(C) | 2.1, 2.2, 3.1, 4.7 | M6.2, S8.6 | finiteness in M6.2, UL part is Lemma S8.6 |
| 6.5 | remark | final | 1.2, 1.3, 1.4, 1.5, 1.6, 2.1, 3.1, 4.1, 4.7 | S11.5 | unchanged (a sketch) |
| 6.6 | remark | conditional (abc) | 1.3, 1.5, 3.1 | S11.6 | unchanged |
| 7.1 | proposition | final | - | S11.1 | unchanged |
| 7.2 | example | final | 1.5, 7.1 | S11.2 | unchanged |
| 7.3 | example | final | 1.2, 1.3, 4.1 | M9.1 | unchanged |
| 7.4 | example | final | - | M9.2 | unchanged |
| 7.5 | example | final | - | M9.3 | unchanged |
| 7.6 | remark | final | 7.1 | S11.3 | unchanged |
| 7.7 | remark | conditional | 1.5, 1.6, 7.1 | S11.4 | unchanged |
| 10.1 | lemma | final | 2.3 | S9.2 | comparison with the formal definitions |
| 10.2 | proposition | conditional (GO) | 3.1, 3.2, 10.1 | S9.3 | unchanged |
| 10.3 | remark | conditional (GO) | 1.3, 1.5, 10.2 | S9.4 | unchanged |
| 10.4 | lemma | conditional (MP) | 1.2, 1.3, 3.1 | S9.5 | unchanged; quotes algorithms from the literature |
| 10.5 | remark | final | 1.2, 1.7, 10.4, 10.6 | S9.6 | history removed |
| 10.6 | proposition | conditional (SP) | 1.2, 3.1, 10.1, 10.2 | S9.7 | unchanged |
| 10.7 | remark | final | 1.2, 1.5, 1.6, 1.7, 2.1, 10.4 | S9.8 | history removed |
| 11.1 | proposition | conditional [abc-C], [abc-L] | - | S10.1 | unchanged |
| 11.2 | remark | final | 11.1 | S10.2 | unchanged |
| 11.3 | theorem | conditional [abc-C], [abc-L] | - | S10.3 | unchanged |
| 11.4 | remark | final | 1.3, 10.6, 11.1, 11.3 | S10.4 | history removed |
| 11.5 | theorem | conditional [V-C] | 1.5 | S10.5 | unchanged |
| 11.6 | theorem | conditional [V-C] | 1.2, 3.2, 6.1, 11.3 | S10.6 | unchanged |
| 11.7 | theorem | (a) final; (b), (c) conditional [V-A] | 1.2, 3.2 | S10.7 | unchanged |
| 11.8 | remark | final | 1.7, 11.7 | S10.8 | unchanged |
| 11.9 | lemma | final, superseded as a tool | 3.1 | S7.3 | was used for the old proof of 11.10(a); now only for Remark S7.4 |
| 11.10 | theorem | superseded by a stronger form | 1.3, 2.1, 4.11, 11.9 | M1.5 | "conic or at most four points" replaced by one polynomial of degree exactly two, for rational squared distances; new direct proof; (b) no longer uses Theorem 4.11 |
| 11.11 | proposition | final (computation in the proof) | - | S7.1 | emptiness for the seven anchors now has a short proof, Theorem M1.3(b) |
| 11.12 | proposition | final (computation in the proof) | 4.23, 4.34, 4.40 | S7.2 | unchanged |
| 11.13 | remark | conditional [V-C]; open question | 2.1, 3.2, 4.11, 4.23, 4.40, 11.5, 11.10 | S7.4 | open question on fewer anchors is in M12 |
| 11.14 | corollary | final | 1.4, 11.10 | M1.6(ii) | merged into Corollary M1.6(ii) |

## Statements that are new in revision 12

| Now | Content | Evidence |
| --- | --- | --- |
| Theorem M1.3 | sharpness statement: the curve of genus one and the emptiness of B(A) for the same seven anchors | written proof; (b) also `check_conic_and_midpoint.py` |
| Theorem M1.5(a) | polynomial of degree exactly two for all points with rational *squared* distances | written proof; formulas tested on 500 random triples |
| Proposition M3.5(i), (iii) | the count of bidegrees for seven anchors, in the main line | written proof; (iii) also Lean, from the fields of `FibreData` |
| Corollary M3.8 | the case of bidegree (1,1), extracted from the proof of Theorem 1.2(a) | written proof |
| Lemma M4.3, Remark M4.4 | midpoint criterion; similar copies of the seven anchors | written proof; exact check |
| Proposition M8.1 | the released formal statement `BombieriLang` implies (BL) | written comparison of definitions; not formalised |
| Remarks S11.7, S11.8 | text of revision 11 (Sections 1.5 and 9) that is now numbered | written; S11.8 also `check_counterexamples.py` |

## Unnumbered material of revision 11

| Rev. 11 | Now |
| --- | --- |
| Section 1.3 (prior work) | M10, shortened; literature for the supplement in S13 |
| Sections 1.5 to 1.12 (accounts of revisions 3 to 10) | `HISTORY.md`; full text in `history/` |
| Section 2.3, 2.4 (UL, announced statement) | S8 |
| Section 8 (Lean, programs) | M11 (summary), S12 (coverage), `README.md`, `VERIFICATION.md` |
| Section 9 (open questions) | M12, S14 |
| numerical search in Section 4.2 | `code/four_four_search.py` and its historical log; no longer described in the text, since the type is excluded by proof |
| Table of hypotheses before and after revision 10 | table of status in S1 |
| Section 11.8 (verification, novelty of revision 10) | S12, S13, `HISTORY.md` |
| Use of AI | short statement in the paper; details in `HISTORY.md` |
