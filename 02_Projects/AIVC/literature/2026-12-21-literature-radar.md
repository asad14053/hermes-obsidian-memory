---
tags: [AIVC, literature-radar, spatial-transcriptomics, imputation, benchmarking]
date: 2026-12-21
previous_radar: 2026-12-18
---

# AIVC Literature Radar — 2026-12-21

Coverage: arXiv records submitted after 2026-12-18 10:00 UTC through 2026-12-21 10:01 UTC, plus date-targeted bioRxiv searches, deduplicated against [[2026-12-18-literature-radar]]. Only one new record met the AIVC relevance bar. arXiv had no weekend announcement after Friday, and no new bioRxiv result was indexed for the searched dates. No new perturbation-model, GRN, multimodal, schizophrenia, or causal-AIVC paper qualified; this note does not pad the list with older records.

## Assessing Predictive Reliability and Biological Consistency of Gene Imputation Methods in Spatial Transcriptomics — READ NOW

**Citation:** Kumar A, Kaur M, Mishra S, Mall R, Gupta S. *Assessing Predictive Reliability and Biological Consistency of Gene Imputation Methods in Spatial Transcriptomics.* arXiv:2612.30660v1 [q-bio.GN] (submitted 2026-12-18 12:50:50 UTC). https://arxiv.org/abs/2612.30660v1

- **Research problem:** Do reference-guided spatial gene-imputation methods recover biologically useful signal, rather than merely maximizing aggregate reconstruction metrics?
- **Method:** Benchmarks eight methods (gimVI, SpaGE, Tangram, stDiff, SpaIM, SpaGene, VISTA, CASPER) using five-fold gene-wise holdout on five ST/scRNA-seq pairs spanning mouse visual cortex, human lung cancer, ulcerative colitis, and breast cancer. Evaluation covers PCC, SRCC, MAPE, clustering recovery, highly variable genes, pathway-specific gene correlations, distributional divergence, and sparsity strata.
- **Key result:** No method dominates. Best gene-wise PCC is modest (0.173 on STARmap to 0.403 on breast cancer); rankings change by dataset and endpoint. VISTA best preserves clustering in colitis and breast cancer (ARI 0.703 and 0.672) despite not leading correlation. Pathway recovery can remain weak even when aggregate reconstruction looks acceptable—for STARmap, pathway SRCC remains below 0.09 for VISTA while Tangram reaches 0.156–0.195. Adding imputed genes can fail to improve, or can degrade, cellular clustering.
- **What is new:** A single benchmark connects gene-level prediction to cell-structure, HVG, pathway, distributional, and sparsity-aware validity, directly exposing metric disagreement.
- **What is bad:** References are tissue-relevant but not sample- or cell-matched; only five datasets are tested; gene-wise random folds do not test platform, donor, disease, cell-type, or panel OOD transfer; pathway sets are selected post hoc from scRNA-seq-derived markers; there is no prospective or perturbational validation. The paper benchmarks rather than introduces a new AIVC method.
- **Why it matters for AIVC:** Spatial imputation should not be treated as ground truth or as a neutral preprocessing step for disease-context AIVC. A model may score well globally while erasing rare-state, pathway, or neighborhood effects. For SCZ/DLPFC, measured targets and imputed genes must be separated in training and evaluation, with uncertainty and downstream biological fidelity reported explicitly.
- **Future idea:** Build a measured-target, donor-held-out SCZ spatial benchmark: mask genes by realistic Xenium panel design; stratify by sparsity and cell type; test pathway direction, rare-cell preservation, spatial autocorrelation, neighborhood effects, and perturbation-response ranking; require calibrated uncertainty or abstention for imputed genes.

## Program implication

Treat spatially imputed expression as uncertain model output, never as equivalent to measurement. Pre-register task-specific validation and retain measured-versus-imputed provenance throughout the AIVC pipeline.
