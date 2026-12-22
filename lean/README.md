# CrossDist: Lean 4 package

Status: the sources are those of revision 10 of the paper (12 December 2026) and have not changed since. The package was
rebuilt and checked completely for revision 12 on 21 December 2026, log `logs/verify_rev12_2026-12-21.log`. The logs of
earlier revisions are kept unchanged.

- Lean 4.33.1, Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`; all dependencies are pinned in `lake-manifest.json`.
- 24 modules, 720 constants, 566 theorems. No `sorry`, no added axiom; axioms used: `propext`, `Classical.choice`,
  `Quot.sound`.
- Five modules import statement files of a pinned mirror of the 41 statements announced on 7 December 2026. The
  announced statements are used only as hypotheses.

## What is and is not verified

No theorem of the paper is verified in Lean as stated. The table of exact coverage is
[FORMAL-COVERAGE.md](../FORMAL-COVERAGE.md). Comments in the sources use the statement numbers of revisions 10 and 11;
[STATEMENT-MAP.md](../STATEMENT-MAP.md) translates them.

## Commands

```
cd lean
./verify.sh                 # needs network access for the Mathlib cache
SKIP_CACHE=1 ./verify.sh    # if .lake/packages is already filled
SKIP_CONE=1 ./verify.sh     # without the replay of all dependencies
```

Expected last line: `== done: all checks passed ==`. The certXiv replay does not run Lean.

The toolchain is pinned in `toolchain.pin`; `verify.sh` copies it to `lean-toolchain` when that file is missing. To use
`lake` or `tools/offline_clean_rebuild.sh` directly, run `cp toolchain.pin lean-toolchain` first. The file is not stored under its usual name because certXiv would
then build this folder on its own, and it counts the upstream statement files, which end in `sorry`, as a failure. This
step was added to `verify.sh` on 22 December 2026, after the log named above; the Lean sources are unchanged.
