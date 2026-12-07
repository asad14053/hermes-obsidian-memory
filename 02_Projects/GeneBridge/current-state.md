---
type: project-state
project: "GeneBridge"
status: active
last_updated: 2026-11-28
confidence: high
---

# GeneBridge — Current State

## Latest execution status — November 16, 2026

- The weekly AIVC/GeneBridge strategy identifies GeneBridge as the nearest publication and preliminary-data route, but the all-fold evidence package is not frozen and no new verified benchmark result was documented.
- Historical DE counts, method ranking/ENVI lead, donor inventory, prediction paths, fold manifests, and current outputs remain **⚠️ VERIFY** until recovered from canonical files and checksummed.
- The next durable gate is a measured-versus-imputed SCZ diagnosis-effect benchmark on identical donor × layer units, with donor bootstrap and diagnosis-level null calibration; reconstruction quality alone is insufficient for disease-effect claims.
- Through November 27, no verified all-fold package, current method/version table, or new benchmark result was documented. Historical counts, ranking, paths, and outputs remain **⚠️ VERIFY**; the evidence-freeze gate is still open.

## Xenium cohort

- Reference cohort: 24 donors.
- Working downstream cohort: 23 donors.
- ✅ DECISION: Br6432 excluded because of corruption.

## Layer mapping

- `spd01 → WMtz`
- `spd02 → L3/4`
- `spd03 → L6`
- `spd04 → WM`
- `spd05 → L5`
- `spd06 → L2/3`
- `spd07 → L1/M`

## Pseudobulk

- 23 donors.
- 7 layers.
- 161 donor × layer combinations.
- 300 genes.
- 161/161 valid.
- 3 unannotated Br5373 cells excluded.
- Historical cell-count range/sample: 743 to 26,781.

## Layer-adjusted DE — historical summary

- `block_correlation = 0.6090113`
- nominal `p < 0.05`: 53
- FDR `< 0.10`: 9
- FDR `< 0.05`: 2
- up at FDR `< 0.10`: 4
- down at FDR `< 0.10`: 5

⚠️ VERIFY these against latest output files before reporting.

## Reference-paper concordance

- Reference paper: bioRxiv DOI `10.64898/2026.02.16.706214`.
- Six figures were discussed as comparison targets.
- “17 SCZ genes” in a reference Figure 6 was noted.
- Key interpretation problem remains donor-level vs cell-type/layer/domain comparability.
