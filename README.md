# When the control sets the ceiling

An audit of control-method scaling in [Open Problems in Single-Cell Analysis](https://openproblems.bio),
the Chan Zuckerberg Initiative funded benchmarking platform published as
[Luecken et al., Nature Biotechnology 43:1035-1040 (2025)](https://doi.org/10.1038/s41587-025-02694-w).

**Status: pre-registered, analysis not yet run.**

## The question

Open Problems normalises every metric against its control methods. From
`src/reporting/generate_qc/script.R`, per metric and per dataset:

```
control_min = min(metric_value) over methods typed control_method
control_max = max(metric_value) over methods typed control_method
scaled_value = (metric_value - control_min) / (control_max - control_min)
```

`control_max` is whichever control scored highest. The implementation draws no distinction
between a positive control, which encodes the answer, and a negative control, which performs
the task randomly or not at all.

When a negative control attains that maximum, a procedure that does not perform the task
defines 1.0 on the scale, and every real method is scored as a fraction of it.

The platform's own quality control does not test for this. Its three `Scaling` checks ask
whether methods fall outside the control-defined band. None asks which control defines the
top of the band.

This repository measures how often that happens, and whether it changes any published ranking.

## What is not claimed

That the platform is wrong to exist, that any method underperformed, or that any ranking is
invalid. A living community benchmark that ships controls at all is better than the bespoke
benchmarks it replaced. If the finding holds it is a correctable defect in a good instrument,
and the fix is proposed alongside it.

This is also not another "simple baselines beat deep models" paper. The platform's own
publication already reports one of those.

## Read this first

[`protocol/PROTOCOL.md`](protocol/PROTOCOL.md) is the pre-registered protocol, frozen
2026-12-05 before any confirmatory analysis, including the three outcomes that would make
this come out null and a declaration of prior exposure to the data.

## Reproducing

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/fetch_frozen.py        # pinned to a commit SHA, not to main
.venv/bin/python scripts/build_coding_sheet.py  # reads method_info only, never results
```

The corpus is pinned to `openproblems-bio/results` at `dbf9aaf7` and
`openproblems-bio/openproblems` at `b8223c2e`. Pinning is deliberate: the platform is a living
benchmark and its results change under you otherwise.

## Licence

Code under the MIT licence. The analysed results are the platform's own, released by them
under CC BY.
