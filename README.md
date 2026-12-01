# aporia

*uncertainty quantification · conformal regression · coverage diagnostics*

## Abstract

A nominally correct overall coverage rate can hide opposite errors in subgroups. Aporia uses simulation and real wine-quality data to separate overall coverage from a descriptive decomposition of subgroup errors.

## Research positioning and contribution

Angelopoulos & Bates introduce conformal prediction and Gibbs, Cherian & Candès (2025) develop conditional guarantees. Braun et al. (2026) explicitly study conditional-coverage diagnostics. Thus the marginal-versus-conditional distinction is established, not a novel discovery. The contribution here is a reproducible paired audit that distinguishes absolute pooled error from weighted absolute subgroup error, reporting the amount hidden by cancellation on a synthetic example and a real dataset.

## Methodology

Fit and calibrate on separate partitions before evaluating. Synthetic: 100 replicates with varying noise scale across a covariate. Empirical: 30 holdouts on 1,359 unique red-wine feature rows, with subgroup cutoff defined from training only. For each split and nominal target, define e_g = coverage_g - nominal and w_g = n_g/n. The cancellation score is sum(w_g abs(e_g)) minus abs(sum(w_g e_g)). Nonnegativity follows from the triangle inequality; the code checks pooled coverage and weights numerically. This is descriptive, not a newly established conformal guarantee.

## Results

| Dataset | Nominal | Overall coverage | Weighted absolute group gap | Mean cancellation gap |
|---|---:|---:|---:|---:|
| Synthetic | 90% | 90.47% | 7.82 pp | 6.04 pp |
| Wine | 90% | 89.23% | 3.01 pp | 0.98 pp |

At 90% nominal coverage, empirical low/high alcohol groups cover 91.74% and 86.85%, respectively. Mean absolute pooled gaps (1.78 pp synthetic, 2.03 pp wine) are averages of per-split absolute errors, not absolute errors of the mean coverage.

![Paired audit](audit_results/audit.svg)

## Reproduce

```sh
python -m pip install -r requirements.txt
python run.py
python study.py
python empirical.py
python audit.py
python tests/test_reproducibility.py
python tests/test_empirical.py
python tests/test_audit.py
```

External data may be provided as a verified local CSV using the empirical script argument and DATA_FILE environment variable for tests. See [full experiment documentation](docs/EXPERIMENTS.md) for dataset provenance, all prior result tables, and source limitations. 

The paired-audit test passed locally. Prior Python empirical and reproduction checks also passed locally; GitHub workflow results are a separate verification step.

## Limitations and responsible interpretation

Subgroup coverage depends on the chosen partition. Small groups can have large sampling fluctuations. Repeated holdouts overlap, and exchangeability is not established for production data. The nonnegative cancellation gap also reflects sampling variability; do not interpret it as a test or an exact conditional guarantee.

## Related literature and datasets

- [Angelopoulos & Bates, A Gentle Introduction to Conformal Prediction](https://arxiv.org/abs/2107.07511)
- [Gibbs, Cherian & Candès (2025), Conditional guarantees](https://doi.org/10.1093/jrsssb/qkaf008)
- [Braun et al. (2026), Conditional Coverage Diagnostics](https://proceedings.mlr.press/v306/braun26c.html)
- [Cortez et al. (2009), UCI Wine Quality](https://doi.org/10.24432/C56S3T)

## Research status

This is an undergraduate exploratory research portfolio, not a peer-reviewed paper. Code and analysis were prepared with AI assistance and should be independently reviewed. The contributions are specific empirical comparisons and audit artifacts, not claims that a method or finding is globally unprecedented.
