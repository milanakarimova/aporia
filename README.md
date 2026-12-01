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
