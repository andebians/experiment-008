# Formal coverage

Package `lean/` (CrossDist; Lean 4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`). Complete build and
check for revision 12: 21 December 2026, log `lean/logs/verify_rev12_2026-12-21.log`, all steps passed. M = main paper, S = supplement.

**No theorem of Section M1 and no theorem of the supplement is verified in Lean as stated.** Status letters: K = proved in Lean without
hypotheses beyond those of the mathematical statement; C = the deduction is proved in Lean from listed hypotheses that
are not derived there; N = not formalised.

| Statement | Status | Lean declarations | What is missing |
| --- | --- | --- | --- |
| Lemma M2.2 (trilateration) | K | `eval_polX_polY`, `mem_distSet_iff`, `distSet_cutOut`, `distVec_injective` | - |
| Irreducibility of W_A and X_A (Section M2) | K | `surfIdeal_isPrime`, `vanishingIdeal_distSurface`, `vanishingIdeal_distSet_isPrime`, `finrank_intermediateField_adjoin_sqrt` | that X_A is closed only for three non-collinear anchors |
| Proposition M2.3 (general type) | N | - | canonical divisors |
| Lemma M3.1 (Riemann-Hurwitz for the cover) | N | only the arithmetic step `genus_le_one_iff`, which assumes k >= 1 and the Riemann-Hurwitz identity | Kummer theory at places, Riemann-Hurwitz; the trivial extension k = 0 is treated in the text |
| Lemmas M3.2, M3.3 | C | `FibreData.parity_z`, `FibreData.ramification_z` | that a curve gives a `FibreData` |
| Lemma M3.4 | hypothesis | its assertions on the multiplicities are fields of `FibreData` | intersection theory |
| Proposition M3.5(i), (iii) | C | `FibreData.seven_bidegree` for seven anchors | as for M3.2; the general range of (i) is not stated |
| Proposition M3.5(ii) | C | `FibreData.bidegree_one_of_le` | as for M3.2, and the inequality of Lemma M3.1 |
| Lemma M3.6; Proposition M3.7(i)-(iii), count in (iv) | K | `moebius_classification`, `three_fixes_of_oddSet`, `oddSet_toMob_encard_le_four_iff`, `six_le_oddSet_toMob_encard` | - |
| Theorem M1.2(a) | N | - | no definition of the geometric genus in Mathlib at this commit |
| Theorem M1.2(b) | N | only the final inequality for eight anchors, `no_curve_collinear` | the geometric proof with the dual curve |
| Theorem M1.3, Example M4.1, Lemma M4.3 | N | - | (b) is elementary and could be formalised |
| Theorem M1.5(a) | N | - | elementary, could be formalised |
| Theorems M1.4, M1.5(b), Corollary M1.6 | N | - | Faltings's theorem |
| Theorem M1.7, Proposition M8.1 | N | - | Theorem M1.2 |
| Lemma M6.1 | K | `adapted_carrier_le_two`, `adapted_circle_unique`, `adapted_two_lines`, `adapted_of_subset_line` | - |
| Lemma S8.5 | K | `exists_small_not_adapted`, `Adapted.mono` | - |
| Example M9.1 | K (that the set is infinite) | module `CollinearExample` | - |
| Example S11.2 | K (the sets A_D, B_D) | module `CircleExample` | - |
| Proposition S2.1 | C, partly N | `FibreData.seven_structure`, `seven_odd`, `three_three_mult`, `three_three_fibres` | see Table 3 of the supplement |
| Lemma S2.2 | identities K, rest N | module `CubicLemma` | translation of the geometric statement |
| Proposition S2.3, Theorem S2.4 | N | - | - |
| Lemma S3.1, Proposition S3.2 | identities K, counting C, rest N | module `FourFour` | see Table 4 of the supplement |
| Proposition S3.3, Sections S4 to S7 | N | - | - |
| Theorems S8.1, S9.1, Proposition S9.7 | reductions C | modules `Instantiate`, `Reduction`, `Effective`, `SpecialSet` | Theorem M1.2 and the hypotheses |
| Section S10 | three identities K, rest N | module `Rev10Identities` | - |

`FibreData` records finitely many points with the values of z and w and the orders, the numbers d_z, d_w, g and mu_i,
and as hypotheses: the degree of each special fibre, the Riemann-Hurwitz inequality for z and for w, the inequality
between branches and multiplicity, and the genus inequality of Lemma M3.4.

## Released formal proofs of the announced statements

On 12 December 2026 Lean proofs of the 41 announced statements were released; we read the statement files of the
readable edition AndrewVSutherland/alpoge-anon-claude at commit d4095ece07abc1a29b3b774a14932f72dc158b13 (accessed 21
December 2026). Proposition M8.1 shows in writing that the released statement `BombieriLang` implies the hypothesis
(BL) of Theorem M1.7. This is not a Lean proof, and the release was neither built nor refereed by us. The package here
uses the statement files of 7 December, not the release.
