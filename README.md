# Data center flexibility in a decarbonizing power system

How much can a power system save by moving data center workloads between hours while delivering the same annual energy? This study models 8,760 hours in a stylized two-region representation of China. It compares an annual emissions cap with a carbon price calibrated against the same target.

## What changes when workloads can shift?

The core cap requires a 35% emissions reduction from the unconstrained, inflexible baseline. Cost savings below use the **inflexible case under the same cap** as the benchmark.

| Shiftable share of data center demand | Annual operating cost saving | Renewable curtailment |
| ---: | ---: | ---: |
| 0% | — | 11.13% |
| 30% | 2.47% | 10.34% |
| 60% | 4.85% | 9.59% |

![Operating outcomes and sensitivity to dispatch selection](figures/core_operating_outcomes.png)

Under carbon pricing, several dispatches can have the same objective value and different emissions. [Part 1](notebooks/PART1_two_zone_flexibility_matrix.ipynb) examines the range of outcomes around fuel-switching prices. The model holds generation, storage and transmission capacity fixed within each case. Annual savings alone cannot establish how much firm capacity could be retired.

## Explore the analysis

| Executed notebook | Main question | Selected output |
| --- | --- | --- |
| [1 · Core dispatch](notebooks/PART1_two_zone_flexibility_matrix.ipynb) | How do the cap and price change the measured value of flexibility? | [Scenario matrix](results/part1_matrix.csv) |
| [2 · Emissions targets](notebooks/PART2_sensitivity_reduction_flexibility.ipynb) | How does tighter policy affect feasibility and savings? | [Sensitivity figure](figures/stringency_identification.png) |
| [3 · Physical constraints](notebooks/PART3_sensitivity_capacity_interconnector.ipynb) | How do renewable capacity and interconnection affect the results? | [Interconnector figure](figures/interconnector_robustness.png) |

Run `python check_results.py` from the repository root with Python 3.11 to recalculate the table and inspect the recorded verification flags. This uses only Python's standard library and the archived CSVs. It does not solve the optimization model.

## Run the model locally

The original hourly data are excluded pending confirmation of redistribution rights. Reproducing the dissertation requires both processed files. Place them beside the notebooks in `notebooks/`. Each file must contain 8,760 hourly rows in matching order. The model pairs rows by position.

| File | Required columns |
| --- | --- |
| `load_baseline.csv` | `East_MWh`, `West_MWh` |
| `pmaxpu_two_zone_2018.csv` | `time_CST`, `West_PV`, `West_Wind`, `East_PV`, `East_Wind` (2018 hourly renewable availability in per unit) |

Use Python 3.11 in a fresh virtual environment. The recorded run used Python 3.11.14. The requirements pin the PyPSA, NumPy and pandas versions recorded in the [audit metadata](results/cap_optimal_set_audit_metadata.csv). Other dependency versions, including HiGHS, are unpinned.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

Open Part 1 and run cells in order, starting with a fresh kernel for each notebook. Keep the working directory set to `notebooks/`. Step 6e generates the audit summary used later in Part 1. This step alone took about 77 minutes in the archived run.

New CSVs and plots are written beside the notebooks, with additional plot copies in `notebooks/submission_figures/`. From the repository root, run `python check_results.py notebooks` to inspect regenerated Part 1 results. The original [tables](results/) and [figures](figures/) remain separate.
