# Public aging benchmark

`data.mat` is Norman Blanken and Bernd Ponick's **Cyclic Multi-Stress Ageing of
Stator Winding Insulation** dataset, downloaded from the Leibniz University
Hannover research-data repository:

- Dataset DOI: <https://doi.org/10.25835/uzurc9my>
- Resource: <https://data.uni-hannover.de/dataset/cyclic-multi-stress-ageing-of-stator-winding-insulation>
- License: Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)
- Retrieval date: 2026-12-29

The public resource contains repeated measurements and lifetime observations
for five straight-pair specimens in each of nine temperature/voltage stress
groups. The source documentation describes the thermal stages as 288 h at
215 C, 96 h at 235 C, and 24 h at 255 C, and the voltage stages as 1 h at
1.00 kV, 0.5 h at 1.25 kV, and 0.2 h at 1.50 kV.

The analysis uses measurements at `cyc01`, and subtracts the documented first
cycle duration from each specimen's measured accelerated-aging lifetime to
form the remaining-life target. These are laboratory accelerated-aging hours,
not calendar hours or demonstrated remaining life in a power-station
generator. The source's MATLAB structures include group-level PD summaries;
those are excluded from specimen-level predictors to avoid assigning an
aggregate group measurement to each specimen.

The source documentation lists `R_iso` in gigaohms, while the
`R_iso_start` values in the MATLAB structure are on a numerical scale that
is not reconciled by the available documentation. The implemented models
exclude this field rather than infer a unit or apply a potentially misleading
transform. It should only be reconsidered after clarification from the
dataset authors.

To re-download the source file:

```sh
curl -L --fail --show-error \
  'https://data.uni-hannover.de/dataset/057a6585-406f-4384-b5d5-c6b187b41cab/resource/d9cea217-9c2a-4465-888e-e7b82304a040/download/data.mat' \
  -o data/data.mat
```

The data file is not modified by the analysis.

SHA-256 of the retrieved `data.mat`:

```text
afc4b78db5c22f3228562a209a9cfe9586a6ee6afaf9ac0937a20157c78e577e
```
