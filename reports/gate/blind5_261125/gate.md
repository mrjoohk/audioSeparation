# Release gate: candidate → **INCONCLUSIVE**

| Rule | Metric | vs | n | change | verdict | note |
| --- | --- | --- | --- | --- | --- | --- |
| wer_vs_fixed_baseline | cpwer | fixed_baseline | 26 | -22.403 | pass |  |
| wer_vs_unprocessed | cpwer | unprocessed | 26 | -0.233 | pass |  |
| der_vs_unprocessed | der | unprocessed | 26 | -53.473 | pass |  |

Regression (wer vs fixed_baseline, fail if degradation >= threshold, threshold 0.5 pp): **inconclusive** (no condition label for 26 of 26 sessions)

| Condition | n | degradation (pp) | fails |
| --- | --- | --- | --- |
| all | 26 | -16.509 | False |
