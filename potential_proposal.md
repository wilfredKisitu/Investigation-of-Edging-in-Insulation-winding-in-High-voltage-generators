# Condition-Based Assessment of High-Voltage Generator Stator-Winding Insulation in Uganda

## Research proposal

**Proposed duration:** 18 months  
**Study design:** prospective, longitudinal, multi-site mixed-methods study with a laboratory-benchmark work package  
**Primary asset:** high-voltage generator stator winding insulation  
**Study setting:** participating power stations in Uganda, subject to owner permission and confirmation of eligible machines  

## Abstract

Stator-winding insulation is exposed to electrical, thermal, mechanical, and
environmental stress throughout generator service. Degradation can lead to
forced outages and expensive winding repairs, but maintenance decisions based
only on fixed intervals or a single condition reading may miss changing
insulation condition. This proposal develops and evaluates a standards-aligned
condition-assessment and maintenance workflow for high-voltage generators at
Ugandan power stations. The study will combine repeated operational and
diagnostic measurements with maintenance records, targeted offline inspection,
and interviews with engineers and technicians. It will document sensor
coverage and maintenance practice, quantify within-machine indicator trends,
and test whether stress- and condition-based indicators add useful
out-of-sample information about independently adjudicated deterioration or
maintenance outcomes. A public accelerated-aging dataset of stator-winding
straight-pair specimens is used as a reproducible method-development
benchmark, not as a substitute for operating-generator data. In the initial
leave-one-stress-condition-out experiment, stress-only ridge regression
achieved a mean absolute error (MAE) of 242.05 accelerated-aging hours,
compared with 231.91 hours for a sensor-enriched ridge model using only
documented cycle-01 specimen features and 808.82 hours for a training-median
baseline. The enriched feature set excludes an insulation-resistance field
whose scale is ambiguous in the source materials. Although it improves
pooled benchmark MAE, two of nine held-out stress groups worsen, so this
result does not establish incremental field value. The proposed field study
will therefore emphasize machine-specific
trending, independent condition adjudication, uncertainty reporting, and
owner-approved maintenance decisions rather than automated shutdown or
unvalidated remaining-useful-life claims.

## 1. Background and problem context

Electrical generators depend on insulation systems that keep conductors at
different potentials separated while tolerating operating voltage, thermal
cycling, mechanical forces, and environmental contamination. Stator winding
insulation is not a single homogeneous material: ground-wall insulation,
turn insulation, slot and end-winding regions, stress grading, supports, and
interfaces can age differently. Thermal oxidation and chemical change,
electrical treeing or partial discharge (PD), vibration and coil movement,
contamination, moisture, and manufacturing or repair defects can act
independently or in combination. A defect can remain localized for some time
before it progresses to a phase-to-ground fault or other loss of service.
Thus, “insulation condition” is a latent engineering state inferred from
measurements, operating context, inspection, and service history; no one
measurement is a complete direct reading of remaining life.

The practical consequence is that maintenance timing is difficult. Calendar
intervals are simple to administer but may not reflect differing duty,
operating temperature, design, age, or repair history. Conversely, acting on
every alarming sensor reading can produce unnecessary inspections or
outages. Reliable condition-based maintenance requires repeated comparable
measurements, an understood baseline, controlled interpretation, and a
planned confirmation path. For example, the online PD standard recommends a
common basis for measurement, installation, noise suppression, and
interpretation; the value of a trend depends on comparability of instrument,
installation, and machine operating conditions [1]. PD is a useful indicator
for some discharge-active defects, but some insulation failures have little
detectable PD and PD activity can arise from sources that do not imply
imminent failure [1, 2]. The monitoring system should therefore combine
electrical indicators with temperature, load, vibration, maintenance records,
and offline checks when justified.

This study is motivated by the presentation *The Impact of Winding Insulation
to the Performance of HV Generator*. It identifies generator reliability,
insulation degradation, maintenance practice, PD, vibration, and predictive
maintenance as areas of concern, with a stated interest in Ugandan machines
from small to large generating units. It also suggests that insulation
degradation may reduce efficiency. That efficiency claim requires direct
measurement: an insulation indicator alone does not quantify conversion
efficiency. The field study will measure output, load, ambient/winding
temperature, and any available loss or heat-rate measures before testing an
association, and will distinguish an association from a causal effect.

The presentation's cited “70%” insulation-failure statistic is not adopted
here. The slides do not identify a traceable source, population, or
denominator, and failure proportions vary with machine type, age, design, and
the way failures are coded. The study will establish the eligible asset
population and inspect actual maintenance records rather than relying on an
unverified headline number.

## 2. Literature review and background studies

### 2.1 Degradation mechanisms and diagnostic indicators

Stator insulation ages under combined stresses. Nageshwar Rao and colleagues'
review describes deterioration mechanisms and condition-monitoring methods,
emphasizing that symptoms and diagnostic techniques should be considered
together rather than interpreted as interchangeable measures [3]. Their
in-service case studies show how PD, dielectric dissipation/tan-delta,
insulation resistance, capacitance, winding resistance, and surge comparison
tests can provide complementary evidence [4]. The relative usefulness of a
test depends on insulation system and defect type. Insulation resistance and
polarization index are valuable routine checks but are not universal
predictors of all defects; a healthy direct-current leakage test does not
rule out every local void or mechanical problem. Similarly, vibration can
indicate mechanical looseness or coil movement but is not itself a dielectric
strength test.

IEC 60034-27-2:2023 establishes a common basis for online PD measurements on
stator-winding insulation of non-converter-driven rotating machines rated
3 kV and above [1]. Its measurement framework addresses equipment,
installation, sensitivity/normalization, noise, and result interpretation.
IEC 60034-27-1:2017 addresses offline PD measurements [5]. IEC
60034-27-3:2015 provides dissipation-factor measurement guidance for
applicable form-wound machine windings, with a stated scope that includes
machines rated 6 kV and higher and relevant construction conditions [6].
IEEE 1434-2014 describes PD methods for AC electric machinery and discusses
their significance and limitations [7]. IEEE 43-2013 sets out procedures
for measuring insulation resistance and polarization index in rotating
machinery [8]. These documents should guide the protocol; numerical alarm
limits must not be copied indiscriminately across different designs.

Stone's perspective on online PD monitoring for rotating-machine stator
insulation underscores the value of trend information and the need to
understand what a measured PD signal can and cannot reveal [2]. In practice,
online PD readings are affected by sensor coupling, noise, load and
temperature, machine design, and the nature and location of the discharge
source. Machine-specific baselines and repeated measurements are therefore
more defensible than a universal magnitude-to-life conversion. IEC
60034-18-32:2022 also matters for the laboratory work: its Type II
electrical-endurance qualification procedures are comparative, using a
candidate insulation system against a reference with service experience [9].
The proposed field study is not a qualification test and will not claim to
certify a material system.

### 2.2 Hydrogenerator and fleet experience

Hydrogenerator insulation problems have long been investigated through
fleet-level failure surveys. The IEEE working-group report on problems with
hydrogenerator thermoset stator windings links failure modes to winding and
generator characteristics [10]. Its continuing relevance is methodological:
fleet-level conclusions require careful description of the machine
population, insulation construction, and failure definitions. Historic
failure frequencies cannot be transferred directly to today's Ugandan
portfolio, where machine age, design, duty, maintenance history, and
operating environment may differ.

The two-part CPRI assessment provides both a review of condition indicators
and practical in-service examples [3, 4]. It supports a planned battery of
tests and serial measurements, rather than a single “pass/fail” diagnostic.
For example, PD and tan-delta/capacitance results can be interpreted
alongside insulation resistance, winding resistance, surge comparison, and
visual inspection, while trend changes prompt a more focused investigation.
This complementarity motivates the proposal's composite but independently
adjudicated condition outcome. The outcome will not be a proprietary weighted
score with arbitrary cutoffs; the panel will document which tests and
maintenance evidence support each status.

### 2.3 Machine learning and predictive maintenance

Machine learning (ML) can help summarize multivariate signals or recognize
patterns in large PD datasets. Lu et al.'s state-of-the-art review surveys
conventional and deep-learning methods for PD detection, localization, and
pattern recognition, while highlighting practical barriers such as
insufficient or imbalanced data, inconsistent measurements, and deployment
constraints [11]. These cautions are directly relevant here. A high
classification score on repeated samples from one machine can be misleading
if a train/test split places near-duplicate readings from that machine on
both sides. Models must be tested on held-out machines or stations, and
performance should include calibration and error measures, not accuracy
alone.

In the proposed application, the first benchmark is deliberately simple:
training-fold median and stress-only regression, followed by
stress-plus-sensor regression. The comparison asks whether condition
features improve prediction beyond exposure context. The analysis uses
whole-stress-group holdout on the public data. It does not claim that ridge
regression is an optimal production model, nor does it test a complex PD
neural network because the available public MATLAB resource does not expose
all underlying pulse/traces as specimen-level tabular inputs in the
reproducible pipeline.

### 2.4 Public evidence for method development

Blanken and Ponick's open *Cyclic Multi-Stress Ageing of Stator Winding
Insulation* dataset provides repeated measurements and lifetime observations
from straight-pair specimens aged under nine combinations of thermal and
voltage stress [12]. Its documentation specifies 215, 235, and 255 C
thermal stages and 1.00, 1.25, and 1.50 kV electrical stages, with different
stage durations. The dataset is valuable because its data, stress levels,
license, and data dictionary are openly documented. The repository cites
companion 2026 analyses of measurement behavior and end-of-life meta-models
[13, 14]. Those works are relevant related studies, but their exact data
splits and evaluation values were not available in the repository
documentation used for this proposal; the present results are therefore
reported as a reproducible re-analysis with explicit comparator models, not
as a reproduction of their published model.

Laboratory straight-pair samples enable controlled stress experiments but do
not reproduce a complete operating generator. They cannot represent all
machine-level stresses, winding geometry, sensor coupling, operating cycles,
maintenance interventions, or Ugandan site conditions. The dataset is used
to test the mechanics of a leakage-aware modeling workflow and to expose
whether first-cycle measured features add signal beyond known stress. It
cannot establish field reliability, real-world remaining useful life, or
efficiency effects.

### 2.5 Research gap

The reviewed sources provide measurement guidance, diagnostic case studies,
and ML methods, but they do not supply a validated condition-to-action model
for the participating Ugandan fleet. There is a local evidence gap in
machine-level longitudinal trends, data completeness, how present
maintenance decisions are made, and whether measured indicators predict
independently documented deterioration or intervention. There is also a
translation gap between accelerated-aging experiments and in-service
generators. The proposed work addresses these gaps in stages: document the
fleet and practice; build a comparable measurement history; assess whether
trends relate to condition/outcomes; and only then validate candidate
predictive models across held-out machines or sites.

## 3. Aim, objectives, questions, and hypotheses

### Aim

To develop and evaluate a standards-aligned, condition-based assessment and
maintenance workflow for high-voltage generator stator-winding insulation at
participating Ugandan power stations.

### Objectives

1. Characterize generator types, insulation/maintenance records, and current
   inspection and monitoring practice at participating sites.
2. Measure repeated online and offline indicators of winding condition,
   including PD where technically applicable, insulation resistance/
   polarization index, temperature, vibration, and available dielectric
   indicators.
3. Estimate within-machine changes in those indicators while accounting for
   load, temperature, site, machine design, and measurement configuration.
4. Evaluate transparent baseline and regularized predictive models against
   independently adjudicated condition or maintenance outcomes using
   machine- and site-held-out validation.
5. Co-design an inspection/maintenance decision workflow with operators and
   engineers, documenting confidence, escalation, and limitations.

### Research questions

1. Which insulation-related indicators change over time, and how do changes
   relate to load, temperature, vibration, and machine characteristics?
2. How are current inspection and maintenance actions initiated, prioritized,
   and recorded?
3. Do repeated sensor features improve out-of-sample identification of
   documented deterioration or maintenance intervention beyond simple
   baselines?
4. What monitoring and confirmation protocol is technically and
   operationally feasible for the participating fleet?
5. Do normalized generator-performance measures covary with independently
   documented insulation condition after accounting for operating conditions?

### Hypotheses

- **H1:** Within-machine changes in one or more standardized insulation
  indicators are associated with independently adjudicated deterioration
  after adjustment for operating state and machine-level covariates.
- **H2:** A sensor-augmented model may improve prediction over a
  prespecified stress/age baseline, but the improvement must persist in
  held-out machines/sites and be calibrated to be considered useful.
- **H3:** Any association between condition and efficiency will be smaller and
  less certain than the association between condition and inspection or
  insulation-related maintenance outcomes unless direct performance data
  support the efficiency analysis.

## 4. Methodology

### 4.1 Design and setting

Use an 18-month prospective, longitudinal, multi-site embedded case study
with quantitative condition monitoring and a qualitative study of
maintenance practice. A retrospective review of available maintenance and
test records will supplement the prospective period. The design is
observational: there is no random assignment of aging or maintenance
exposure. A laboratory benchmark work package uses public accelerated-aging
data for method development. The public benchmark and the Ugandan operational
cohort will be analyzed and reported separately.

Eligible machines are high-voltage generators at participating Ugandan
power stations with owner authorization, access to the relevant winding
records, and a safe means of collecting comparable measurements. Sampling
will be stratified by plant type and machine capacity bands inspired by the
presentation (small/rural units, intermediate units, and large units).
Capacity in MW is not a proxy for rated voltage; rated terminal voltage,
drive type, winding construction, and online-PD standard applicability must
be verified for each machine. Where the accessible fleet is small, invite
all eligible units (a fleet census) rather than selecting a convenient
subset. Report the invitation/participation flow and machine-level reasons
for exclusion.

The actual number of generators and sites is not specified in the
presentation. A final sample-size target must therefore follow an access
inventory and pilot, not an invented number. Repeated readings do not
replace independent machines. The primary precision calculation will use
pilot estimates of within-machine correlation, expected deterioration
events, and missingness, with simulation for a clustered longitudinal
design. If failure or intervention events are too few for a reliable
survival model, the study will restrict inference to trends and condition
adjudication and label event prediction as exploratory.

### 4.2 Measures and data collection

**Machine and site register.** Record asset identifier (pseudonymized for
analysis), station, generator type, capacity, rated voltage, winding/insulation
type where known, commissioning/rewind dates, maintenance/repair history,
drive/converter type, test equipment, sensor type/location, and measurement
configuration.

**Operational covariates.** At each reading capture timestamp, output/load,
voltage/current where available, winding and ambient/coolant temperature,
operating hours, starts/stops, and relevant vibration. Source and resolution
of each signal must be documented. If high-frequency data are available,
retain raw waveforms or instrument summaries with calibration and
configuration metadata; do not silently aggregate time series across load
states.

**Online PD.** Where generator rated voltage, construction, and sensor
installation permit, follow IEC 60034-27-2:2023 and equipment procedures.
Document couplers/sensors, installation point, sensitivity, noise and
interference assessment, phase-resolved pattern availability, operating
load/voltage, and instrument identifier. Store both calibrated instrument
outputs and context. Use the same instrument/setup where practicable.
Changes of sensor, calibration, or signal chain must be marked and not
treated as a natural condition trend without a comparability check.

**Offline tests.** During planned outages and only under approved safe
procedures, record insulation resistance and polarization index using IEEE
43; use offline PD per IEC 60034-27-1 and dissipation-factor testing per
IEC 60034-27-3 only when scope and equipment conditions apply. Record test
voltage, temperature, connections, cleaning/drying state, and elapsed time
after shutdown. Visual inspection, wedge/end-winding observations, and
repair findings are coded using a predefined form. A planned test battery
must be approved by station engineering and must never override manufacturer
or owner safety procedures.

**Performance outcomes.** Collect net electrical output and, where the plant
already measures it reliably, water/steam/fuel input and auxiliary loads.
Analyze efficiency only from a documented and appropriate energy-balance
method, adjusted for head, flow, load, ambient conditions, and turbine/
prime-mover effects. If direct efficiency data are not available, remove
efficiency claims from the inferential analysis and report only electrical
condition and reliability outcomes.

**Maintenance and failure outcomes.** Review several preceding years of work
orders if accessible, recording failure mode, date, outage duration, repair,
winding finding, and the evidence triggering the intervention. Use a
pre-specified condition panel including a protection/maintenance engineer
and a researcher to categorize each timepoint as stable, worsening, or
confirmed deterioration, and to document the supporting evidence. The panel
should be blinded to model predictions and should distinguish confirmed
insulation defects from alerts without confirmation.

**Qualitative component.** Conduct semi-structured interviews with
purposively selected generator operators, maintenance technicians,
electrical engineers, asset managers, and relevant contractors. Aim for
role/site diversity and continue within the approved schedule until
information sufficiency is reached; a feasibility range of approximately
12–20 interviews is a planning estimate, not a population statistic.
Questions address inspection triggers, availability and trust in data,
alarm response, resource constraints, record quality, and acceptable
decision-support outputs. Obtain consent; remove names and commercially
sensitive identifiers.

### 4.3 Analysis plan

**Data quality.** Create a data dictionary and trace every field to an
instrument, record, or interview code. Check timestamps, units, ranges,
missingness, calibration, and duplicate records. Keep missing values
explicit; do not substitute a normal reading for a missing sensor value.
Create a stable per-machine baseline and mark measurement-system changes.
The source public benchmark contains an `R_iso_start` field whose reported
unit and numerical scale are not reconciled by the available documentation.
To resolve this ambiguity in the implemented comparison, the feature is
excluded rather than transformed or interpreted; future use requires
confirmation from the dataset authors. The remaining benchmark sensor inputs
are specimen-level cycle-01 impedance, inductance, capacitance, temperature,
and polarization-index field.

**Descriptive and qualitative analysis.** Describe machine and measurement
coverage by site and machine stratum; report medians, ranges, and proportions
with denominators. Analyze interviews thematically using a codebook that
starts from the research questions and allows emergent themes. Maintain an
audit trail of revisions and use a second reviewer on a subset of coded
material. Integrate the two strands in joint displays: for example, contrast
observed missingness/monitoring coverage with technicians' explanations of
how data are used.

**Longitudinal condition analysis.** Primary quantitative outcomes are
within-machine trajectories and panel-adjudicated condition change. Use
mixed-effects models with machine nested in station (random intercepts,
and random slopes only if supported by data) for repeated continuous
indicators. Adjust for measured load, temperature, measurement method, and
known design covariates. Use robust or transformed residual methods where
required by diagnostics. Report effects and uncertainty, not only p-values.
Sensitivity analyses exclude changed sensors, unstable operating conditions,
and unverified metadata.

**Predictive models.** Establish a simple baseline first (current
maintenance rule or stress/age-only predictor), then compare a regularized
model using sensor trends. If outcome is a time-to-event with censoring,
consider a prespecified survival model with time-varying covariates and
station/machine clustering only when event counts support it. If the
outcome is ordinal condition, use an ordinal or calibrated binary model as
appropriate. Separate machine identifiers from predictor fields. All
preprocessing and feature selection occur within each training fold.
Validation groups at the machine level; where numbers permit, reserve a
whole site for external validation. Compare MAE/RMSE for continuous outcomes,
calibration and Brier score for probabilities, and discrimination (e.g.,
C-index) for survival outcomes. Provide confidence intervals using
machine/site resampling, and report baseline comparisons and uncertainty.
Do not use a random row split.

**Efficiency association.** If the necessary measurements exist, fit a
separate model for normalized efficiency including load, head/flow or
prime-mover input, temperature, and site/machine effects. Define the
efficiency measurement window independently of the insulation score.
Observational associations will not be described as causal unless a
defensible causal design and confounder set are justified.

### 4.4 Public benchmark experiment and preliminary results

The accompanying implementation (`run_analysis.py`) downloads no data at
runtime; the licensed file is stored in `data/data.mat`, and provenance is
in `data/README.md`. It loads the public MATLAB file, extracts five
specimens from each of nine stress groups, uses cycle-01 features, and
constructs the remaining-life label by subtracting the published first-cycle
duration. It compares:

1. the median remaining life in the training folds;
2. ridge regression on thermal temperature and electrical voltage only; and
3. ridge regression on those stress terms plus specimen-level impedance,
   inductance, capacitance, temperature, and a polarization-index field.

Validation leaves one complete temperature-voltage group out at a time
(nine folds). Five specimens from the held-out stress combination are
predicted together. The regression target is log remaining life; model
predictions are exponentiated to laboratory hours. The ridge penalty is
fixed at 1.0; standardization parameters are fitted on training data only.
PD aggregate fields are excluded to avoid misrepresenting one group summary
as five independent specimen measurements.

| Model | MAE (h) | RMSE (h) | sMAPE | R-squared |
|---|---:|---:|---:|---:|
| Training-fold median | 808.82 | 991.91 | 71.43% | -0.198 |
| Stress-only ridge | 242.05 | 391.07 | 20.69% | 0.814 |
| Stress + sensor ridge (unit-ambiguous field excluded) | 231.91 | 346.64 | 16.85% | 0.854 |

These are preliminary re-analysis results on accelerated-aging exposure,
not operational RUL hours. Stress-only substantially outperforms the
training-median baseline in MAE. After excluding the unit-ambiguous
resistance field, the sensor model's pooled MAE is 4.2% lower and RMSE is
11.4% lower than stress-only. However, sensor-model MAE is higher in two of
nine held-out stress groups, and there are only five specimens per group.
This sensitivity analysis resolves the avoidable feature-unit problem and
shows a promising but unstable benchmark improvement; it does not justify
deploying the model in stations. It does justify retaining documented,
repeatable sensor trends as candidate predictors for a field study and
testing incremental value using independent generator and site holdouts.

The Hannover repository also cites Blanken and Ponick's 2026 measurement
analysis and Blanken, Laajouzi, and Ponick's 2026 polynomial end-of-life
meta-model [13, 14]. The repository documentation does not supply enough
detail to reproduce their validation split and metrics. The table above is
therefore a comparison among explicit baselines on the shared public
benchmark data; it is not presented as a head-to-head replication of those
conference papers.

### 4.5 Reproducibility and safeguards

Pin the analysis environment and retain code, data dictionary, source-data
version, random seeds where stochastic procedures are introduced, model
specification, and split assignments. The current benchmark uses deterministic
ridge regression and deterministic leave-one-group-out folds. A unittest
suite checks cohort count, fold coverage, finite outputs, and basic model
behavior. Before field analysis, register outcomes, eligibility, missing-data
rules, model comparisons, and decision thresholds with the participating
asset owners. Report any departures from protocol. Model outputs are
decision support only; maintenance, shutdown, and safety actions remain with
authorized engineering staff.

## 5. Ethics, access, and operational safety

Obtain research ethics approval and written permission from each asset owner
before reviewing work orders, installing sensors, interviewing staff, or
collecting site data. Use non-identifying asset codes in research files and
keep the re-identification key with the owner. Restrict interview recordings
and operational records to approved study staff; define retention and
deletion dates. Do not publish station vulnerabilities, proprietary
operational details, or identifiable staff comments without explicit
authorization. Sensor installation and offline electrical testing require
qualified personnel, outage coordination, lockout/tagout and site safety
procedures, and manufacturer/owner approvals. The research protocol must not
cause an unsafe test or interrupt generation without authorization.

## 6. Work plan (18 months)

| Months | Work package | Deliverable |
|---|---|---|
| 1–2 | Ethics, site/asset access, fleet inventory, data-sharing agreements | Approved protocol and eligible-machine register |
| 3–4 | Pilot measurements, instrument comparability, interview guide, sample-size simulation | Pilot report and frozen data dictionary |
| 5–12 | Repeated measurements, retrospective records, interviews, outage inspections | Curated longitudinal and qualitative datasets |
| 13–14 | Data quality closure, condition-panel adjudication, thematic coding | Locked analysis dataset and coded themes |
| 15–16 | Prespecified longitudinal and predictive analyses; held-out machine/site tests | Model and uncertainty report |
| 17–18 | Mixed-method integration, owner review, dissemination and maintenance workflow | Final thesis/report, protocol, and decision-support recommendation |

## 7. Resources and feasibility

The presentation contains an initial budget estimate of UGX 12,872,000 and
mentions PD equipment, hired electrical test equipment, temperature and
speed instruments, travel, and contingency. That estimate should be treated
as a preliminary planning figure, not a verified cost: quotations, duties,
shipping, calibration, installation, data storage, personnel time, ethics,
travel to multiple sites, and the cost of online-PD systems require
confirmation. Before fieldwork, obtain vendor quotations and decide whether
the most feasible strategy is to use existing station PD systems, hire
portable equipment, or restrict PD measurements to machines with existing
sensors. The research plan should budget for qualified measurement
personnel and calibration before buying additional devices.

Feasibility gates are: (i) enough participating machines and complete
baseline records; (ii) agreement on compatible repeated measurements; (iii)
access to independent maintenance or inspection outcomes; and (iv) adequate
event counts for the intended predictive analysis. If any gate fails, narrow
the study to descriptive condition monitoring, reliability of the data
pipeline, and maintenance-practice analysis instead of making unsupported
predictive claims.

## 8. Expected contribution and limitations

Expected outputs are a fleet and maintenance-practice map; a standards-based
measurement and data dictionary; longitudinal baseline trends; an evaluated
comparison of simple and sensor-enriched models; a list of conditions for
which PD or offline tests are applicable; and an owner-reviewed
condition-based escalation workflow. A clear negative or inconclusive model
result is useful: it prevents costly adoption of a model that fails to add
value beyond simple operational context.

Limitations include a potentially small number of independent generators,
rare failure events, incomplete historical records, differences in
instrumentation and winding designs, and the possibility that measured
alarms prompt maintenance that changes the subsequent observed outcome.
Eighteen months may be too short to observe enough insulation failures to
estimate long-term survival reliably. The open straight-pair benchmark is
accelerated laboratory aging, not machine-scale operational evidence. The
study will not extrapolate its laboratory-hour prediction to field years,
claim causation from association, or generalize from participating sites to
all Ugandan generators without a defined sampling frame.

### Limitations not resolved in this study

The following limitations remain and are not represented as solved by the
benchmark re-analysis:

1. **No operational Ugandan generator validation.** The open benchmark
   consists of accelerated-aged straight-pair specimens. Neither more
   careful cross-validation nor a lower benchmark error can establish
   transport to complete in-service generators. External validation on
   representative machines and sites is still required; the dataset is
   laboratory-aging evidence [12], while IEC PD guidance has a defined
   machine and measurement scope and does not detect every insulation defect
   [1].
2. **No confirmed field sample frame or failure-event count.** Participating
   sites, machine count, usable history, and confirmed insulation events
   have not been supplied. Consequently, a defensible field sample size and
   reliable survival/RUL model cannot yet be fixed. Prediction-model sample
   size depends on outcome incidence, candidate parameters, and anticipated
   model performance rather than a universal observations-per-predictor
   shortcut [15].
3. **Short prospective follow-up and rare events.** An 18-month window may
   not capture enough confirmed insulation failures or repairs to validate
   long-horizon remaining life. If event counts are inadequate, the study
   must report condition trends and feasibility rather than claim validated
   RUL. This is a data/follow-up limitation, not one that model choice can
   correct [15].
4. **PD is not a complete insulation test.** Online PD is inapplicable to
   machines outside the standard's scope and cannot detect every
   insulation-related defect; trends and corroborating inspection remain
   necessary [1, 2].
5. **Efficiency causality is not identified.** An observational association
   between insulation indicators and measured performance can be confounded
   by load, temperature, prime-mover conditions, and maintenance. Without
   appropriate direct efficiency measurement and a causal design, the
   study cannot attribute an efficiency change to insulation degradation
   [16].
6. **Cross-site heterogeneity remains.** Differences in winding construction,
   sensors, operating practices, and records may prevent one pooled model
   from transferring uniformly. Internal-external validation by held-out
   centers and later independent external validation are recommended before
   deployment [17].

These are explicit stop conditions: if field access, independent outcomes,
adequate event counts, or measurement comparability are unavailable, the
deliverable should remain a descriptive condition-monitoring and
maintenance-practice study rather than a deployed predictive-maintenance
model.

## References

1. International Electrotechnical Commission (IEC). (2023). *IEC
   60034-27-2: Rotating electrical machines - Part 27-2: On-line partial
   discharge measurements on the stator winding insulation*. IEC Webstore:
   <https://webstore.iec.ch/en/publication/64620>.
2. Stone, G. C. (2012). A perspective on online partial discharge monitoring
   for assessment of the condition of rotating machine stator winding
   insulation. *IEEE Electrical Insulation Magazine*, 28(5), 8–13.
   <https://ieeexplore.ieee.org/document/6268437>.
3. Nageshwar Rao, B., Mallikarjunappa, K., Sundara Rajan, J., Ramachandra, B.,
   & Sudhindra, A. (2010). Assessment of stator winding insulation. Part 1 -
   Review of deterioration mechanisms and condition monitoring techniques.
   *Power Research - A Journal of CPRI*.
   <https://cprijournal.in/index.php/pr/article/view/686>.
4. Nageshwar Rao, B., Mallikarjunappa, K., Keri, C. D., Afzal Ahamed, T. R.,
   Sudhindra, A., & Ramachandra, B. (2010). Assessment of stator winding
   insulation. Part 2 - Tests on in-service machines. *Power Research - A
   Journal of CPRI*, 77–85.
   <https://cprijournal.in/index.php/pr/article/view/687>.
5. IEC. (2017). *IEC 60034-27-1: Rotating electrical machines - Part 27-1:
   Off-line partial discharge measurements on the winding insulation*.
   <https://webstore.iec.ch/en/publication/29254>.
6. IEC. (2015). *IEC 60034-27-3: Rotating electrical machines - Part 27-3:
   Dielectric dissipation factor measurement on stator winding insulation*.
   <https://webstore.iec.ch/en/publication/23948>.
7. IEEE. (2014). *IEEE Std 1434-2014: Guide for the Measurement of Partial
   Discharges in AC Electric Machinery*.
   <https://standards.ieee.org/standard/1434-2014.html>.
8. IEEE. (2013). *IEEE Std 43-2013: Recommended Practice for Testing
   Insulation Resistance of Electric Machinery*.
   <https://standards.ieee.org/standard/43-2013.html>.
9. IEC. (2022). *IEC 60034-18-32: Rotating electrical machines - Part 18-32:
   Functional evaluation of insulation systems (Type II) - Electrical
   endurance qualification procedures for form-wound windings*.
   <https://webstore.iec.ch/en/publication/62641>.
10. Evans, D. (1981). IEEE working group report of problems with
    hydrogenerator thermoset stator windings, Part I - Analysis of survey.
    *IEEE Transactions on Power Apparatus and Systems*, PAS-100(7),
    3284–3291. <https://doi.org/10.1109/TPAS.1981.316668>.
11. Lu, S., Chai, H., Sahoo, A., et al. (2021). Condition monitoring based on
    partial discharge diagnostics using machine learning methods: A
    comprehensive state-of-the-art review. *IEEE Transactions on Dielectrics
    and Electrical Insulation*. <https://doi.org/10.1109/TDEI.2020.009070>.
12. Blanken, N., & Ponick, B. (2025). *Cyclic Multi-Stress Ageing of Stator
    Winding Insulation* [Data set]. Leibniz University Hannover research-data
    repository. <https://doi.org/10.25835/uzurc9my>. License: CC BY-SA 4.0.
13. Blanken, N., & Ponick, B. (2026). Comprehensive measurement analysis of
    the cyclic multi-stress ageing of stator winding insulation. In *27th
    International Conference on Electrical Machines (ICEM)*, Funchal,
    Madeira, Portugal. Listed as related evaluation work by the dataset
    repository; confirm proceedings metadata before final formal
    submission.
14. Blanken, N., Laajouzi, L. Y., & Ponick, B. (2026). Polynomial generator:
    A meta-model for predicting the lifetime of stator winding insulation.
    In *International Conference on Electrical Machines and Systems
    (ICEMS)*, Singapore. Listed as related end-of-life evaluation work by the
    dataset repository; confirm proceedings metadata before final formal
    submission.
15. Riley, R. D., Ensor, J., Snell, K. I. E., Harrell, F. E., Martin, G. P.,
    Reitsma, J. B., Moons, K. G. M., Collins, G., & van Smeden, M. (2020).
    Calculating the sample size required for developing a clinical prediction
    model. *BMJ*, 368, m441. <https://doi.org/10.1136/bmj.m441>.
16. Hernán, M. A., & Robins, J. M. (2020). *Causal Inference: What If*.
    Chapman & Hall/CRC. Online text:
    <https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/>.
17. Steyerberg, E. W., & Harrell, F. E. (2016). Prediction models need
    appropriate internal, internal-external, and external validation.
    *Journal of Clinical Epidemiology*, 69, 245–247.
    <https://doi.org/10.1016/j.jclinepi.2015.04.005>.
