---
tags: [AIVC, literature-radar, perturbation-prediction, linear-baseline, spatial-transcriptomics, causal-inference, rare-cell-states, multimodal-foundation-model]
date: 2026-11-25
previous_radar: 2026-11-23
---

# AIVC Literature Radar — 2026-11-25

Coverage: arXiv and bioRxiv releases after the 2026-11-23 10:07 UTC radar through 2026-11-25 10:01 UTC. Compared exact titles against prior radar session history and the prior saved radar note. These five titles were not previously reported. The 2026-11-23 v2 of *Benchmarking virtual cell models for in-the-wild perturbation response* was excluded because v1 was already saved and reported on 2026-09-12. All five below are preprints; LeCellModel is marked accepted at NeurIPS 2026. Results are author-reported.

## 1. BiPert — READ NOW

**Citation:** Sharma A, Zelezniak A. *How Far Can Linear Go? BiPert, a Unified Framework for Single-Cell Perturbation Modelling.* arXiv:2611.31227v1 (2026-11-23). https://arxiv.org/abs/2611.31227v1

- **Problem:** Transfer perturbation responses to unseen cellular contexts and infer which gene was perturbed from the resulting expression profile.
- **Method:** Closed-form low-rank linear decomposition into shared perturbation codes and context-specific loadings; BiPert-FS adapts with a few measured perturbations, and BiPert-ID uses decomposed prototype similarity plus target-gene expression loss for inverse identification.
- **Key result:** On COMPASS, held-out-context de-biased Pearson was 0.47 versus 0.38 for COMPASS-X; on Orion, 0.25 versus 0.12. On four held-out lines, BiPert-ID top-10 recall was 0.656 versus 0.540 for ExPert. However, over all 34 ExPert views, ExPert was slightly better overall (0.482 versus 0.449), with BiPert's advantage concentrated in genuinely unseen donors and 9/10 unseen cell lines.
- **New:** Unifies forward response prediction and inverse perturbation identification through the same interpretable decomposition, and connects transferability with identifiability.
- **Bad:** The full-benchmark headline is not a universal win; ExPert benefits when the test donor/type was partly represented in training, and prior-informed TabICL slightly beats BiPert on COMPASS (0.48 versus 0.47). Linear low-rank effects may miss nonlinear combination, dose, niche, and rare-state responses.
- **AIVC relevance:** This is now a mandatory baseline. A Biology + Perturbation Graph Transformer must beat BiPert specifically under donor-, diagnosis-, cell-type-, and dataset-held-out tests, not only random perturbation splits.
- **Idea:** Use BiPert's shared code and donor/context loadings as an explicit base predictor, then train the graph-transformer only on cross-fitted nonlinear residuals; test whether residual gains survive SCZ donor-held-out evaluation.

## 2. SpaDAG — READ NOW

**Citation:** Back K, Choi J. *Bayesian Learning of Spatially Heterogeneous Causal Structure in Spatial Transcriptomics.* arXiv:2611.33094v1 (2026-11-24). https://arxiv.org/abs/2611.33094v1

- **Problem:** A single tissue-wide GRN cannot represent edges that appear, disappear, or reverse direction across pathological regions.
- **Method:** Bayesian spatially varying DAGs defined on a tissue triangulation; each edge gets its own spatial inclusion pattern, local acyclicity permits regional direction reversals, and an MCMC component-reversal move explores connected regions efficiently.
- **Key result:** Outperformed competitors in simulations with and without direction reversals. In a renal-cell-carcinoma/adjacent-kidney section, inferred networks differed sharply by region and the EPAS1–HGF direction reversed across the tumor boundary.
- **New:** Provides posterior support for location-specific edge presence and orientation without forcing one global topological order.
- **Bad:** Causal orientation comes from observational assumptions, including spatially constant gene-wise error variance for identifiability; evidence is simulation plus one cancer section, not perturbational validation. Scalability to genome-wide graphs and robustness to cell-type composition are unclear.
- **AIVC relevance:** Directly challenges a fixed DLPFC GRN. The biological graph should vary by layer, cell type, diagnosis, and niche, with uncertainty on every edge.
- **Idea:** Fit a compact SpaDAG over SCZ-relevant modules across DLPFC layers, use posterior edge probabilities as a soft graph prior, and validate predicted regional direction reversals with Perturb-seq or spatial co-culture interventions.

## 3. CASPER — READ NOW

**Citation:** Ni Y. *CASPER: Discovering Spatially Resolved Causal Cell-Cell Communications.* arXiv:2611.31108v1 (2026-11-23). https://arxiv.org/abs/2611.31108v1

- **Problem:** Ligand–receptor co-expression cannot establish that neighboring ligand exposure changes a receiver pathway because shared tissue environment confounds both.
- **Method:** Bayesian structural equation model relating sender ligand exposure, receiver receptor expression, and pathway activity while a Gaussian Markov random field absorbs shared spatial environment.
- **Key result:** Reduced bias versus ordinary regression and outcome-only spatial regression in simulations. Across four Xenium datasets, it distinguished support for fibroblast IL6 → ciliated-epithelial inflammatory activity from weaker evidence for fibroblast VEGFA → endothelial angiogenesis, although CellPhoneDB enriched both pairs.
- **New:** Moves spatial communication from co-expression enrichment toward an explicitly identified exposure-effect estimand.
- **Bad:** Identification assumes known/distinguishable spatial covariance, constant coefficients, and independent homoskedastic structural errors; it tests specified ligand–receptor–pathway triples rather than discovering an unrestricted network. Real-data evidence is observational and cancer-focused.
- **AIVC relevance:** Spatial ligand/receptor edges should not be fed into the AIVC as causal facts. CASPER-like confounder adjustment supplies a stronger prior and a concrete falsification test.
- **Idea:** Estimate microglia/astrocyte/endothelial ligand effects on neuronal SCZ pathway scores in DLPFC, then prospectively perturb the highest- and lowest-support pairs in multicellular neural cultures.

## 4. LeCellModel — SAVE

**Citation:** Karin G, Bakulin A, Yosef N. *LeCellModel: Interpretable Density Estimation over the Gene Expression Manifold.* arXiv:2611.30955v1 (2026-11-23); accepted NeurIPS 2026. https://arxiv.org/abs/2611.30955v1

- **Problem:** Single-cell embeddings are optimized for labels, while rare-state detection, perturbation scoring, and gene attribution are added later and may not respect learned geometry.
- **Method:** LeJEPA/SIGReg learns an isotropic-Gaussian latent; the encoder-projector Jacobian log-volume (JEPA-SCORE) becomes a within-cell-type relative typicality score, with score gradients used for gene-level attribution.
- **Key result:** Best total scIB score on HLCA Core (0.689 versus 0.658 for scVI), Heart v2 (0.760 versus 0.727 for Harmony), and narrowly on Pancreas (0.741 versus 0.736 for scVI). JEPA-SCORE remained stable as stimulated-cell prevalence rose from 1% to 10% and found disease-enriched IPF programs, including a CD177+ activated-Treg state enriched 6.57-fold over the CD4 baseline.
- **New:** Derives rare-state scoring and feature attribution directly from representation geometry rather than a separate anomaly model.
- **Bad:** The score is relative typicality, not calibrated density or uncertainty; it depends on training/augmentations, and gradients are markers of geometry, not causal drivers. Novel states need replication; this is not a perturbation-response generator.
- **AIVC relevance:** Useful for evaluating whether an AIVC preserves rare SCZ- or perturbation-responsive states that mean-expression metrics erase.
- **Idea:** Add a donor-stratified typicality-preservation metric: require predicted post-perturbation cells to reproduce measured rare-state prevalence and pathway-linked JEPA-SCORE while separating model uncertainty from biological rarity using replicates.

## 5. VirTues-M2 — SAVE

**Citation:** von Querfurth B, Klein L, Vincent-Cuaz C, et al. *A multimodal foundation model for tissue proteomics and morphology in cancer.* arXiv:2611.31451v1 (2026-11-23). https://arxiv.org/abs/2611.31451v1

- **Problem:** H&E is ubiquitous but molecularly shallow; spatial proteomics is rich but sparse, expensive, imperfectly registered, and panel-inconsistent across cohorts.
- **Method:** Marker-identity-aware vision transformer jointly pretrained on H&E and spatial proteomics, designed for missing/partially paired modalities and variable panels; supports phenotyping, panoptic segmentation, virtual staining, biomarker discovery, and reinforcement-learning marker-panel selection.
- **Key result:** In 1,053 treatment-naive NSCLC patients with paired data, discovered high- and low-risk tissue signatures that stratified survival in discovery and independent validation cohorts and reportedly outperformed existing stratification schemes.
- **New:** Unifies multimodal tissue representation with adaptive assay design rather than treating virtual staining, segmentation, and biomarker selection as separate models.
- **Bad:** The central validation is observational cancer prognosis, not perturbation prediction; virtual staining can produce plausible but biologically wrong channels, and the abstract does not establish brain, disease, donor, or intervention transfer. Prospective clinical/interventional validation is absent.
- **AIVC relevance:** Suggests that the independent program should evolve from a transcript-only virtual cell toward a multimodal virtual tissue, but this is a later-stage extension rather than the immediate SCZ perturbation core.
- **Idea:** Pretrain a DLPFC RNA–spatial-protein–histology model and use adaptive panel selection to identify the smallest measured marker set that preserves SCZ niche states and perturbation-response prediction.

## Program implication

BiPert changes the immediate benchmark; SpaDAG and CASPER change the graph's epistemic status; LeCellModel adds a rare-state evaluation axis; VirTues-M2 points to a future virtual-tissue program. Near-term architecture rule: start with a donor/context-aware linear base, learn only residual nonlinear dynamics, treat spatial/GRN edges as uncertain and assumption-dependent, and evaluate rare-state preservation separately from average expression accuracy.
