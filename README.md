# aporia

*statistical uncertainty · prediction intervals*

A point estimate does not describe prediction uncertainty. This classroom simulation uses independent training, calibration and test splits to illustrate split conformal regression and the coverage-width trade-off.

| Nominal coverage | Observed coverage | Width |
|---|---:|---:|
| 80% | 89.00% | 2.9816 |
| 90% | 94.33% | 3.6307 |
| 95% | 96.33% | 4.0930 |

![Pilot results](results/summary.svg)

These are finite-sample observations from one synthetic draw, not evidence of exact conditional coverage. The theoretical marginal guarantee relies on exchangeability. See [Angelopoulos & Bates](https://arxiv.org/abs/2107.07511).

Run: `pip install -r requirements.txt`, then `python run.py`.

## Extended study · marginal versus subgroup coverage

The pilot assumes constant error variance. The extended study simulates a fictional continuous score with error standard deviation increasing with a covariate. Across 100 seeds, the model is trained on 600 observations, calibrated on 400, and evaluated on 500. Subgroups are defined before analysis at the covariate midpoint.

| Nominal | Overall | Low covariate | High covariate |
|---:|---:|---:|---:|
| 80% | 80.66% | 93.35% | 68.10% |
| 90% | 90.47% | 98.34% | 82.70% |
| 95% | 95.41% | 99.59% | 91.28% |

![Extended study](study_results/study.svg)

Marginal coverage can be close to nominal while subgroup coverage differs. This is an illustration of the distinction between marginal and conditional guarantees, not an alternative conformal method. See [Gibbs, Cherian & Candès, Conformal Prediction with Conditional Guarantees](https://arxiv.org/abs/2305.12616) for a treatment of the latter problem.

Run `python study.py`. The summary includes across-replicate standard deviations, not confidence intervals. All results concern synthetic data and are not suitable for real decisions about students.
