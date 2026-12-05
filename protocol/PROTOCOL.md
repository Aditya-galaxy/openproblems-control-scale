# When the control sets the ceiling

**An audit of control-method scaling in a reference single-cell benchmarking platform.
Pre-registered protocol, written before any confirmatory analysis.**

**Design.** Computational meta-research. The unit of analysis is a (task, release, metric) triple.
The outcome is a property of the benchmark's scoring scheme, not of any method it ranks and not of
any biology.

**Phenomenon under study.** Scale degeneracy in control-normalised benchmarks. Where a benchmark
anchors its score scale to the best-performing control method, and a control that performs the
task trivially or randomly attains that maximum, the normalised scale stops measuring the task.
Real methods are then scored as a fraction of what doing nothing achieved.

**Platform under study.** Open Problems in Single-Cell Analysis, https://openproblems.bio.
Published as Luecken et al., Nature Biotechnology 43:1035-1040 (2025),
doi:10.1038/s41587-025-02694-w. Open full text of the earlier version:
doi:10.21203/rs.3.rs-4181617/v1.

**Relation to existing critique.** The published literature on this platform and on single-cell
benchmarking argues that complex methods fail to beat simple baselines. At least twelve such
evaluations exist, and the platform's own paper reports one of them, that logistic regression beats
Seurat and scANVI on label projection. This study asks a different question. It does not ask
whether methods beat baselines. It asks whether the scale against which both are measured is
well-formed. That question is upstream of every ranking the platform publishes and has not, as of
the date below, been addressed.

## The question

**Primary.** Across the platform's deposited results, in what fraction of (task, release, metric)
triples is the highest-scoring control method a negative control, so that the top of the
normalised scale is set by a procedure that does not perform the task?

**Secondary.** Among triples where this occurs, what happens to the published method ranking when
those metrics are removed from the aggregate?

**Tertiary.** Does prevalence change across successive releases of the same task? That is, is the
platform converging on well-formed scales or not?

## Why it is worth asking

Four facts motivate it, all documented in the platform's own materials.

1. **The scale is anchored to controls.** The Methods state that the optimum score for a metric is
   "the maximum score achieved by any baseline method" and random performance is "the minimum score
   achieved by any baseline method", with all method scores normalised so optimum is 1 and random
   is 0.
2. **The design intent is that controls bracket performance.** Each task must contain "two baseline
   methods, which provide upper and lower bounds for performance of the task."
3. **The platform already knows controls disagree.** The same Methods note that "metrics in a task
   may be optimised by different baseline methods." The consequence of a negative control being the
   optimising one is not addressed.
4. **Their quality control does not test for it.** The deposited `quality_control.json` files run
   scaling checks against exactly two conditions, `best_score <= 2` and `worst_score >= -1`. These
   test whether a method falls outside the control-defined band. Neither tests which control defines
   the top of that band. In task_batch_integration v2.0.0, 673 of 676 scaling checks sit at
   severity 0.

If the primary estimate is non-trivial, then an unknown share of the platform's published
per-metric scores are normalised against a meaningless ceiling, and the aggregate scores built from
them inherit it. Because this platform is positioned as the field's reference benchmark and is used
as a development target, the error propagates into method selection and method design.

## Motivating pilot, and its status

An exploratory scan on 2026-12-05 over the latest release of each task found that in 41 of 99
metrics across 8 tasks, a control method matching a negative-control name pattern outranked every
non-control method.

**This number is not a result and will not be reported as one.** It used an unofficial aggregation
(mean over datasets of mean over metrics, unscaled) and a regular expression over method names to
guess control polarity. It is recorded here only to document that this protocol was written with
prior exposure to the data, which is a deviation from blind pre-registration and is declared rather
than concealed. The confirmatory analysis replaces both the aggregation and the classification.

## What this is not

It is not a claim that the platform is wrong to exist or that its recommendations are invalid. A
living, standardised, community-run benchmark is better than the bespoke benchmarks it replaced,
and the platform ships controls at all, which most benchmarks do not. The finding, if it holds, is
a correctable defect in a good instrument.

It is not a claim that any method or any contributor underperformed.

It is not biology, and it cannot say which single-cell method anyone should use.

## Corpus

The deposited results of the platform, frozen before analysis:

- `openproblems-bio/results` at commit `dbf9aaf75cd4beb26f14f273c9e83056c7b3dce5` (2026-11-03)
- `openproblems-bio/openproblems` at commit `b8223c2edcc67106f44b43e7e3fb68fcc1d5873b` (2026-11-27)

As frozen, this is 15 tasks and 43 releases. Every release directory contributes `results.json`,
`method_info.json`, `metric_info.json`, `dataset_info.json` and, where present,
`quality_control.json`.

**Inclusion.** All releases of all tasks are included, release candidates and development versions
alike, because the tertiary question is about change over releases. Release status is recorded as a
covariate, and the primary estimate is reported both over all releases and over final releases only.

**No release is excluded after seeing its results.** If a release cannot be parsed, the failure and
its reason are recorded in the outputs.

## Classification of controls

This is the step that decides the study, so it is fixed here.

Control methods are identified by the platform's own `type` field in `method_info.json`, value
`control_method`. No name matching is used for identification.

Polarity is assigned by coding, not by pattern. Each distinct control is coded into one of three
classes from its `name`, `label`, `summary` and `description` fields only:

- **Negative.** The description indicates the control does not use the task's ground truth and
  performs the task randomly, trivially, or not at all.
- **Positive.** The description indicates the control uses the task's ground truth, or otherwise
  encodes the answer.
- **Ambiguous.** Neither is determinable from the description.

**The coder is masked to all scores and rankings.** Coding is performed from a file containing only
the four text fields, shuffled, with task identity retained because the meaning of a control depends
on its task. A second coder codes an independent sample of at least 40 controls. Agreement is
reported as Cohen's kappa. Disagreements are resolved by discussion and the pre-resolution kappa is
reported, not the post-resolution one.

**Ambiguous controls are treated as positive** in the primary analysis. This is the conservative
direction: it can only reduce the primary estimate.

## By-design cases

Some negative controls are expected to score well on some metrics for sound reasons. An identity
transform should score highly on a metric asking whether a preprocessing step preserved
coexpression. A no-integration control should score highly on a biological-conservation metric,
because that is the known half of the integration trade-off.

These are not excluded. They are classified, from the metric's own documented definition in
`metric_info.json` and the task description, into:

- **Expected.** The metric's definition makes a high score by this control the correct behaviour.
- **Unexpected.** It does not.

This classification is also performed masked to scores, by the same two-coder procedure, and is
reported separately. The headline estimate is the unexpected class. The expected class is reported
alongside it, because a scale anchored by an expected-but-trivial control is still a degenerate
scale even when the metric is behaving correctly, and readers should be able to see both numbers.

## Analysis

**Scoring.** Scores are computed using the platform's own scaling implementation at the frozen
commit, not a reimplementation. If the implementation cannot be invoked directly, the
reimplementation is validated against the platform's published per-metric scaled scores and the
agreement is reported before any primary estimate is computed.

**Primary estimate.** The proportion of (task, release, metric) triples in which the argmax over
control methods is a control coded negative and unexpected. Reported with a 95% interval from a
cluster bootstrap resampling tasks, not triples, because triples within a task are not independent.

**Secondary.** For each affected task and release, recompute the aggregate method ranking with
affected metrics removed. Report Kendall's tau against the ranking computed with all metrics, and
the number of releases in which the rank-1 method changes. A tau near 1 with no rank-1 changes means
the defect is real but inconsequential, and that is a reportable finding.

**Tertiary.** For tasks with three or more releases, report the primary proportion by release in
publication order. No trend test is pre-specified; with 43 releases across 15 tasks the data do not
support one, and any trend is described rather than tested.

**Multiplicity.** The primary estimate is a single proportion. No correction is required. The
secondary and tertiary analyses are descriptive and are labelled as such.

## What would make this come out null

Written down now so it cannot be reinterpreted later.

- **Classification dissolves it.** If, coded properly and masked, negative controls rarely top the
  control set, the pilot's 41 of 99 was an artefact of name matching and unscaled aggregation. That
  is the most likely null and it is a publishable one, because it establishes that the platform's
  controls behave as designed.
- **It is real but inert.** If the proportion is substantial but removing affected metrics leaves
  rankings essentially unchanged, the defect does not reach the conclusions users draw. This is
  reported as such, without rescuing the result by switching to a different outcome.
- **Everything is expected.** If nearly all affected triples fall into the expected class, the
  finding becomes a documentation point rather than a defect.

In all three cases the result is written up and deposited. No outcome of this study justifies
abandoning it, and the outcome will not be chosen after seeing the numbers.

## Known limits, written down now

- **One platform.** Findings describe Open Problems and do not generalise to other benchmarks
  without further work.
- **Polarity coding is a judgement.** It is masked and double-coded, but it is still a judgement,
  and kappa will be reported whatever it is.
- **No methods are re-run.** The analysis rests entirely on deposited results. A deposited score
  that is itself wrong cannot be detected here.
- **Thin tasks.** Several tasks have a single dataset or a single metric. Per-task estimates for
  those are weak and are reported with their denominators visible.
- **Version drift.** The Methods quoted above are from the open earlier version. The published 2025
  version has 12 tasks where the earlier had 10, so the scaling scheme may have been revised.
  Before the primary analysis, the scheme is verified against the platform's current code and
  against `openproblems-bio/nbt2025-manuscript`. If it has changed, this protocol is amended in
  public and the amendment is dated.
- **Prior exposure.** The author ran the exploratory scan described above before writing this
  protocol. The confirmatory analysis is specified here in full, but this is not a blind
  pre-registration and is not described as one.

## Amendments

Any change to this protocol after the first confirmatory run is appended below with a date and a
reason, and the original text is left intact. No silent edits.

## Outputs

1. The audit, as a manuscript, with all code and intermediate tables public and rebuilding from the
   frozen commits by a single script.
2. A proposed quality-control condition, submitted as a pull request to the platform alongside its
   existing `best_score` and `worst_score` checks. The constructive half is not optional. A defect
   report without the check that would have caught it is worth less, and the platform's documented
   contribution route exists precisely for this.

---

Frozen 2026-12-05, before any confirmatory analysis.

Aditya Kumar, Independent Researcher, Pune, India.

## Verification log

**2026-12-05. Scaling scheme verified against current source. No amendment required.**

The limits section required the scaling scheme to be checked against the platform's current code
before any confirmatory analysis, because the quoted Methods came from the earlier open version.
That check is done.

Source: `src/reporting/generate_qc/script.R` at commit `b8223c2`, function `check_metric_scaling`.
The implementation computes, per metric and per dataset:

    control_range = results filtered to control methods, grouped by dataset_name,
                    summarised as control_min = min(metric_value),
                                   control_max = max(metric_value)

    scaled_value  = (metric_value - control_min) / (control_max - control_min)
    scaled_value  = if (!maximize) 1 - scaled_value

`control_min` and `control_max` are the minimum and maximum over every method typed
`control_method`. **No distinction between positive and negative controls exists anywhere in the
implementation.** The premise of this study is therefore confirmed in current code, not only in the
published description.

One refinement follows and is adopted: scaling is performed **per dataset**, not pooled across
datasets. The exploratory pilot pooled. The confirmatory analysis will group by dataset_name as the
source does.

The three existing checks in the `Scaling` category are confirmed as:

1. Percentage of scaled scores outside the control range should be less than 10%
2. The worst scaled score should be less than 10% outside the control range
3. The best scaled score should be less than 10% outside the control range

All three test whether methods fall outside the control-defined band. None tests which control
defines the top of the band. The proposed check in Output 2 belongs in `check_metric_scaling` in
this file, alongside these three.

**2026-12-05. Coding feasibility confirmed.**

The frozen corpus is 258 files, 22 MB, listed with byte sizes in
`data/frozen/MANIFEST.json`. It yields **57 distinct control methods across 14 tasks**, which is
the full coding workload. Every one of the 57 has both a non-empty `summary` and a non-empty
`description`, so no control has to be coded from its name alone.

Because 57 is small, the second coder codes **all 57** rather than the sample of at least 40 the
protocol specifies. This strengthens the design and is recorded here as a deviation in the
conservative direction.

`data/coding/controls_to_code.csv` is committed before any coding is entered, so the sheet's
contents at generation time are fixed in history.
