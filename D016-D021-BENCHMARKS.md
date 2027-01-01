# D016–D021 development benchmark specification

These local synthetic benchmarks search a typed integer/Boolean grammar, not arbitrary executable code. Candidates are bounded inert trees; evaluation is exact on disjoint training/check rows. The synthetic audit splits for D016–D018 are authored, fixed, non-final tests. D019–D021 are development studies with no independent final evaluation.

| Cycle | Pairing and comparison | Primary interpretation |
| --- | --- | --- |
| D016 | Four distinct synthetic audit families × twelve seeds, five search configurations | Exact solutions, not expressibility of a hand-authored control |
| D017 | Six synthetic audit families × twelve seeds; adaptive, typed breadth-first and depth-stratified enumeration with ablations | Exact solves and actual work, not equivalent work merely because caps match |
| D018 | Eight audit families × twelve seeds, eleven arms, full and half caps | Bound attained cost; deeper candidates do not count as solves |
| D019 | Four main development families × four seeds, disjoint prior fit and governed rounds | Exact on 12 train + 24 check rows; descriptive study with limited paired power |
| D020 | Eight development families × eight seeds and separate diagnostic splits | Exact conditional composition solves on 12 + 28 rows; paired seed-level test with Holm and family nonregression |
| D021 original | Twelve development families × eight seeds, five arms | Exact on 12 + 28 rows; family-cluster sign flip and Holm |
| D021 fallback | Four distinct arithmetic families × twelve paired seeds, two arms | Exact solves on 12 + 28 rows; paired seed-block exact test plus two-family gate |

For the arithmetic comparison, X1 and X3 were solved by the original policy, X2 was the targeted recombination case, and X4 remained unsolved. These labels characterize observed development outcomes, not a reproducible specification for the unexported task generator. Pair ordinals are opaque and should not be treated as task definitions.

## Metering and reporting

Report ceilings and attained work separately. Record row-level scalar calls, including failed inverse scans and root evaluations, along with failed candidate generation, bank/join/index work, cap drops and any other charged categories the preregistration declares. Separate CPU/wall measurements from deterministic work units. Publish all per-family solve counts, paired contrasts, gate failures, preregistered stopping/exclusions, and the restrictions on interpretable generalization. A reproducible public projection does not imply runnable access to the sealed tasks.

## Reproduce the released results

The [canonical evidence package](https://github.com/cainstudio/cain-42-public-evidence/tree/main/research/d016-d021) contains separate reports, exact per-family outcome summaries, an arithmetic pair table, source digests and a standard-library checker. Follow its checksum instructions and run the checker to reconstruct the public D021 comparisons. Full campaign reproduction needs the original package and is not claimed from this spec. The [public RSI index](https://github.com/cainstudio/cain42-rsi) connects the research sequence and future milestones.
