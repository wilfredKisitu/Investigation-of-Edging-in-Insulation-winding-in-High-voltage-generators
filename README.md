# HV Generator Stator-Winding Insulation Investigation

Research materials, a reproducible laboratory-benchmark analysis, and a
proposed field methodology for studying high-voltage generator stator-winding
insulation condition and maintenance in Uganda.

## Lead contributor

**Wilfred Kisitu** — lead researcher and primary contributor
([@wilfredKisitu](https://github.com/wilfredKisitu)).

## Project documents

- [`potential_proposal.md`](potential_proposal.md) — full research proposal,
  literature review, field methodology, benchmark comparison, and unresolved
  limitations.
- [`implementation.tex`](implementation.tex) — implementation and experiment
  report, including the complete Python listing.
- [`agentic_reasoning.md`](agentic_reasoning.md) — auditable evidence,
  assumptions, experiment decisions, results, and remaining evidence needs.
- [`run_analysis.py`](run_analysis.py) — reproducible grouped-holdout
  benchmark implementation.
- [`results/metrics.json`](results/metrics.json) and
  [`results/predictions.csv`](results/predictions.csv) — benchmark metrics and
  out-of-fold specimen predictions.

## Benchmark and reproduction

The analysis uses the public **Cyclic Multi-Stress Ageing of Stator Winding
Insulation** dataset by Blanken and Ponick. The dataset, source link, license,
provenance, and checksum are documented in [`data/README.md`](data/README.md).
The benchmark contains 45 laboratory straight-pair specimens from nine
temperature/voltage stress groups; it is not operational generator data.

Set up the Python dependencies and run the analysis and tests:

```sh
python -m pip install -r requirements.txt
python run_analysis.py
python -m unittest discover -s tests -v
```

The evaluation holds out all five specimens from one complete stress group
per fold. In the current run, training-median, stress-only ridge, and
stress-plus-sensor ridge achieved MAE of 808.82 h, 242.05 h, and 231.91 h,
respectively. These are accelerated-aging exposure hours, not field remaining
life. The sensor model performed worse than stress-only in two of nine held-out
groups, and has not been validated on operating generators.

## Data and scope notes

The source dataset is licensed CC BY-SA 4.0; see [`data/README.md`](data/README.md)
for attribution and details. The original PowerPoint presentation supplied
for this work is intentionally not included in this repository. Field claims
remain conditional on site access, suitable operational records, independent
condition outcomes, and external validation.
