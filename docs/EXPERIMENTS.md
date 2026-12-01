# aporia

*statistical uncertainty · prediction intervals*

A point estimate does not describe prediction uncertainty. This classroom simulation uses independent training, calibration and test splits to illustrate split conformal regression and the coverage-width trade-off.

| Nominal coverage | Observed coverage | Width |
|---|---:|---:|
| 80% | 89.00% | 2.9816 |
| 90% | 94.33% | 3.6307 |
| 95% | 96.33% | 4.0930 |

![Pilot results semantically retained](../results/summary.svg)

These are finite-sample observations from one synthetic draw, not evidence of exact conditional coverage. The theoretical marginal guarantee relies on exchangeability. See [Angelopoulos & Bates](https://arxiv.org/abs/2107.07511).

Run: `pip install -r requirements.txt`, then `python run.py`.

## Extended study · marginal versus subgroup coverage

The pilot assumes constant error variance. The extended study simulates a fictional continuous score with error standard deviation increasing with a covariate. Across 100 seeds, the model is trained on 600 observations, calibrated on 400, and evaluated on 500. Subgroups are defined before analysis at the covariate midpoint.

| Nominal | Overall | Low covariate | High covariate |
|---:|---:|---:|---:|
| 80% | 80.66% | 93.35% | 68.10% |
| 90% | 90.47% | 98.34% | 82.70% |
| 95% | 95.41% | 99.59% | 91.28% |

![Extended study](../study_results/study.svg)

Marginal coverage can be close to nominal while subgroup coverage differs. This is an illustration of the distinction between marginal and conditional guarantees, not an alternative conformal method. See [Gibbs, Cherian & Candès, Conformal Prediction with Conditional Guarantees](https://arxiv.org/abs/2305.12616) for a treatment of the latter problem.

Run `python study.py`. The summary includes across-replicate standard deviations, not confidence intervals. All results concern synthetic data and are not suitable for real decisions about students.


## Reproducibility and verification

Run `python study.py` for the extended study and `python tests/test_reproducibility.py` for the regression checks. The tests regenerate both experiments in an isolated temporary directory and compare every committed numerical CSV against the new output (relative tolerance 1e-7, absolute tolerance 1e-9); they also check the expected replicate count and generated figures. Both checks passed locally with Python 3.12.14 and the pinned dependencies. CI repeats these checks in GitHub Actions.

The experiments are educational simulations; no claims of novel algorithms, publication, or real-world validity are made. Code and analysis were prepared with AI assistance and should be independently reviewed before academic use.


## Empirical study · real data

[Wine Quality, UCI](https://doi.org/10.24432/C56S3T), red subset, 1,359 unique feature rows. Across 30 separate-within-split train/calibration/test partitions, nominal 90% intervals cover 89.23% overall, 91.74% below the training median alcohol and 86.85% at or above it. This is descriptive empirical coverage, not a conditional guarantee. Repeated splits overlap; exchangeability is not established for production data.

![Empirical study](../empirical_results/empirical.svg)

Reproduce with `python empirical.py` and `python tests/test_empirical.py`. The script retrieves the documented public mirror and verifies its normalized SHA-256 fingerprint; alternatively, pass the matching CSV path as the first argument and set DATA_FILE to that path when running the tests. Raw records are not included in this repository. Both empirical tests passed locally; for external datasets the verified local file was supplied. This is a literature-informed empirical project, not a claim of a previously unpublished method.
