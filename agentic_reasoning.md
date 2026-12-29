# Auditable decision and experiment log

> This file records the evidence, decisions, assumptions, and checks needed to
> reproduce the work. It is not a transcript of private chain-of-thought.

## 1. Input and scope

- **Input reviewed:** the 15-slide presentation *The Impact of Winding
  Insulation to the Performance of HV Generator*.
- **Research need extracted:** understand stator-winding insulation aging in
  high-voltage generators; combine operational condition data, maintenance
  practice, and stakeholder experience; assess monitoring/predictive
  maintenance in Uganda.
- **Constraints visible in the presentation:** sites and machine capacities
  vary widely; a 1.5-year study is proposed; candidate measurements include
  partial discharge (PD), temperature, vibration, insulation resistance, and
  experimental insulation tests. The presentation does not provide operational
  machine data, a confirmed sampling frame, or named plant permissions.
- **Claim screened:** the slide's “70%” stator-insulation failure statement is
  not used as a study fact. The deck does not provide a traceable source or
  define the population/denominator; the proposal requires a verifiable,
  population-specific failure baseline instead.

## 2. Evidence and methodology decisions

1. **Use standards for measurement, not generic PD thresholds.** IEC 60034-27-2
   (2023) is the relevant online-PD framework for non-converter-driven
   machines rated 3 kV and above; IEC 60034-27-1 covers offline PD; IEC
   60034-27-3 addresses dielectric dissipation factor where applicable; IEEE
   43-2013 covers insulation resistance and polarization index. These scopes
   mean rated voltage and drive type must be checked machine by machine.
2. **Do not treat one absolute PD reading as remaining life.** The standards
   and Stone (2012) support measurement consistency and trend interpretation;
   PD does not detect every insulation defect and depends on design, sensor
   installation, noise, operating conditions, and baseline. Trend/context and
   offline inspection are therefore retained.
3. **Separate public laboratory evidence from field evidence.** The public
   Blanken–Ponick dataset has 45 accelerated-aged straight-pair specimens in
   nine temperature/voltage groups, not operating Ugandan generators. It is
   suitable for a reproducible method-development benchmark, not for
   transferring absolute life in hours to a power station.
4. **Avoid specimen leakage.** All five specimens from one temperature/voltage
   condition are held out together in each fold. Repeated measures from the
   same stress cell cannot appear on both sides of a test split.
5. **Use a transparent baseline before a complex model.** The implemented
   comparisons are a training-fold median, stress-only ridge regression, and
   stress-plus-sensor ridge regression. Ridge regularization is fixed at 1.0;
   preprocessing statistics are calculated inside each training fold.
6. **Keep measurements at specimen level and require interpretable units.**
   Group-level PD summary fields in the MATLAB file are excluded rather than
   copied to five specimens. The initial prototype included a log-transformed
   insulation-resistance field, but inspection found that the source's
   documented unit and numerical scale were not reconciled. The final model
   excludes that field; its source ambiguity is therefore no longer a
   predictor-validity risk.

## 3. Experiment record

- **Data citation:** Blanken, N. and Ponick, B. (2025), *Cyclic Multi-Stress
  Ageing of Stator Winding Insulation*, Leibniz University Hannover
  repository, DOI [10.25835/uzurc9my](https://doi.org/10.25835/uzurc9my);
  CC BY-SA 4.0. Retrieved 2026-12-29.
- **Landmark:** measurement cycle 01, after one documented thermal/electrical
  stress cycle.
- **Label:** specimen lifetime less the documented first-cycle duration. The
  result is remaining accelerated-aging exposure in laboratory hours.
- **Validation:** leave one whole temperature-voltage group out; nine folds;
  45 specimens receive one held-out prediction per model.
- **Reproducible implementation:** `run_analysis.py`; tested with Python
  3.14.4, NumPy 2.6.0, and SciPy 1.18.1. Dependency bounds are in
  `requirements.txt`; commands and raw-data attribution are in
  `data/README.md`.
- **Input checksum:** SHA-256
  `afc4b78db5c22f3228562a209a9cfe9586a6ee6afaf9ac0937a20157c78e577e`.
- **Initial feature audit:** the first exploratory sensor model included a
  log transform of the `R_iso_start` field. Since source documentation and
  the encoded scale were not reconciled, that model was not retained as the
  primary comparison.
- **Final result:** median baseline MAE 808.82 h; stress-only ridge MAE
  242.05 h; stress-plus-sensor ridge MAE 231.91 h. The enriched model RMSE
  is 346.64 h (stress-only: 391.07 h), and sMAPE is 16.85% (stress-only:
  20.69%). Its pooled MAE is 4.2% lower; however, per-group sensor-model MAE
  is worse in two of nine held-out groups. This removes one avoidable
  feature-definition ambiguity and gives a promising but unstable result,
  not field validation.
- **Interpretation:** stress-only performance is a useful internal baseline
  on this accelerated-aging benchmark, not evidence that operational
  generator lifetime can be predicted from stress alone. The field proposal
  retains sensors for condition trending and adjudication, while treating
  incremental predictive value as a testable hypothesis.
- **Validation status:** the benchmark script and data-schema/unit tests pass.
  This verifies reproducibility and leakage-aware evaluation on the public
  laboratory dataset. It does not constitute external validation on Uganda
  plants, proof of a causal efficiency effect, or deployment validation.
- **Why unresolved limits remain:** the dataset itself is laboratory
  accelerated-aging evidence [12]; prediction-model sample size requires
  outcome and performance assumptions [15]; online PD has a bounded scope
  and misses some defect classes [1, 2]; causal claims require more than an
  observational association [16]; and independent center/site validation
  is recommended before model transfer [17]. Bibliographic details and
  links are in the proposal's reference list.

## 4. Literature decisions

The proposal prioritizes the IEC/IEEE test standards, the public experimental
dataset, established stator-insulation reviews/case studies, a machine-PD
monitoring perspective, and an ML review that explicitly describes data and
deployment barriers. The title and metadata for each source are listed in
`potential_proposal.md`. The two 2026 companion conference analyses named by
the dataset repository are cited as related work, but are not claimed as a
numerically replicated benchmark because their exact split and metric details
were not available in the repository documentation.

## 5. Known limits / next evidence needed

- Confirm which Ugandan generator owners/sites and rated voltages can
  participate; the slide's 2–600 MW span describes capacity, not rated
  generator voltage.
- Obtain actual maintenance/inspection outcomes and comparable historical
  records. Without failure events or independent condition adjudication, a
  field RUL model cannot be validated.
- Verify sensor model, calibration, PD installation, interference controls,
  operating load/temperature covariates, and safety approvals before field
  deployment.
- The source unit/scale for `R_iso_start` remains unresolved, but the
  implemented models exclude it. Confirm access to specimen-level PD traces
  before treating PD as an individual predictor.
- Confirm field sites, machine counts, independent inspection/failure
  outcomes, follow-up, and comparable instruments. Without these, field
  validation and evidence-based power/sample-size calculations are
  impossible.
- Run a pilot and event-count/power simulation before fixing a final sample
  size or fitting a multi-parameter event model.
