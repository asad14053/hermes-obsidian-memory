---
tags: [AIVC, literature-radar, spatial-transcriptomics, transformer, multimodal-single-cell, foundation-models, perturbation-evaluation]
date: 2026-11-13
previous_cutoff: 2026-11-11T10:01:10Z
screened_through: 2026-11-13T10:01:11Z
---

# AIVC Literature Radar — 2026-11-13

Compared with [[2026-11-11-literature-radar]] (The Delta Gap, stMIND, PertVI, scBIG++, scGPL). None of these five appeared in the prior radar or searchable AIVC radar history. SpaAxFormer and CellVocal were posted later on November 11, SCALEMAP on November 12, and the two arXiv papers were submitted after the exact previous cutoff. Results below are author-reported; SpaAxFormer, CellVocal, and SCALEMAP are unreviewed bioRxiv preprints; the arXiv review and PDO resource are also preprints. No new schizophrenia-specific perturbation paper met the threshold; SpaAxFormer is directly relevant because it benchmarks human DLPFC spatial transcriptomics.

## 1. SpaAxFormer — READ NOW
**Citation:** Lee C, Xie X. *SpaAxFormer: Fine-Grained Token Modeling of Spatial Transcriptomics with Axial Transformers.* bioRxiv 2026.11.10.765756, posted 2026-11-11. https://doi.org/10.64898/2026.11.10.765756

- **Problem:** Spatial models often collapse a cell to one token, losing explicit gene identity, or model all cell–gene pairs jointly at prohibitive cost.
- **Method/result:** A factorized axial transformer first contextualizes gene tokens within each cell and then exchanges the state of each corresponding gene across spatial neighbors. A separate CLS token supports cell-level summaries; gene reconstruction, CLS-conditioned reconstruction, and contrastive learning provide supervision. Imputation was strongest on the tested human DLPFC datasets but mixed across other platforms. Post-hoc spatial refinement consistently improved mean ARI on the Visium domain datasets where applied, and the reported single-slice component-addition experiment improved ARI as CLS reconstruction and contrastive losses were added.
- **New:** Preserves explicit gene correspondence while separating within-cell gene attention from across-neighbor spatial attention; this is unusually close to a pure-transformer alternative to a spatial GNN/GAT.
- **Bad:** The abstract does not report effect sizes, and performance outside DLPFC is explicitly mixed. Domain gains partly depend on post-hoc spatial refinement rather than the encoder alone. The work evaluates imputation and clustering—not perturbation response, donor transfer, SCZ biology, causal edges, or unseen spatial contexts.
- **AIVC value/idea:** Use its two-axis attention as the pure-transformer arm of the AIVC architecture study: perturbation-conditioned gene attention within cells plus gene-matched attention across DLPFC neighbors. Compare it against GAT, graph transformer, and nonspatial transformer under donor × layer × perturbation holdouts, with and without post-hoc smoothing.

## 2. CellVocal — READ NOW
**Citation:** Wang S, Wang J, Lai X, Wang J, Xu Y. *CellVocal Attributes Transcriptional Dynamics to Spatial Signalling.* bioRxiv 2026.11.10.765542, posted 2026-11-11. https://doi.org/10.64898/2026.11.10.765542

- **Problem:** Static ligand–receptor maps do not show how local signaling contributes to transcriptional state transitions or which sender cells and signaling modules drive inferred dynamics.
- **Method/result:** Integrates spatial RNA velocity with cell–cell communication and decomposes velocity into intrinsic and communication-associated components, then attributes the latter to signaling modules and neighboring sender cells. It recovered simulated trajectories and communication perturbations and produced spatially restricted programs in mouse brain, gut, and lung; examples linked NCAM1–NCAM1 to lower cell-cycle velocity, MIF–CD74+CD44 to declining melanocytic programs, and hepatocyte ANGPTL4–SDC1 to matrix-remodeling dynamics in acute liver failure.
- **New:** Converts ligand–receptor maps into a sender- and module-attributed dynamic influence network rather than a static interaction score.
- **Bad:** RNA velocity, ligand–receptor compatibility, and spatial proximity are all indirect, so their errors can compound. The named findings are associations with predicted velocity, not intervention-identified causal effects; no held-out perturbation or prospective blockade validates attribution.
- **AIVC value/idea:** Add CellVocal-like attribution as an interpretable spatial dynamics head, but require sender-specific ligand perturbations or receptor blockade as ground truth. In DLPFC, test whether glial-neuronal niche effects improve held-out perturbation deltas beyond intrinsic-only and rewired-neighborhood controls.

## 3. SCALEMAP — SAVE
**Citation:** Guan L, He C. *Scalable Multi-omics Diagonal Integration from Self-Mapping.* bioRxiv 2026.11.10.765642, posted 2026-11-12. https://doi.org/10.64898/2026.11.10.765642

- **Problem:** Diagonal integration must align RNA, chromatin, and protein datasets measured in different cells, often with incomplete feature links; anchor search and refinement become expensive at atlas scale.
- **Method/result:** Self-mapping decodes a cross-modality profile and maps that prediction back to its own observed input, avoiding explicit cross-cell anchor matching. Across transcriptomic, epigenomic, and proteomic benchmarks, SCALEMAP reportedly matched or exceeded leading methods while using less compute; it integrated more than 1.5 million profiles in under five minutes with under 20 GB peak memory.
- **New:** Replaces explicit cross-modal cell matching with reconstruction-to-self consistency, making weak-linkage diagonal integration practical at atlas scale.
- **Bad:** Integration accuracy is not intervention fidelity. Self-consistency can preserve reconstructable shared structure while erasing modality-specific or disease-specific biology; the abstract provides no perturbation, donor-OOD, spatial, or causal benchmark.
- **AIVC value/idea:** Use self-mapping only as a scalable modality interface for RNA/ATAC/protein priors. Add perturbation-aware cycle tests: an intervention encoded in one modality should predict the correct delta in another while preserving donor- and SCZ-specific residuals.

## 4. Knowledge Boundaries of Foundation Models — SAVE
**Citation:** Cai T, Kleist A, Patel J, Malinverni D, Taylor AK, Sharan M, Umeton R, Babu MM. *AI for Biologists: The Knowledge Boundaries of Foundation Models in the Age of Agentic Systems.* arXiv:2611.17015v1, 2026. https://arxiv.org/abs/2611.17015v1

- **Problem:** Biological foundation models and agents are deployed without an explicit statement of the inputs, tasks, and conditions over which their outputs are reliable.
- **Method/result:** A review organizes knowledge boundaries around five design elements—data, architecture, training, evaluation, and post-training adaptation—and synthesizes evidence that single-cell foundation models can fail zero-shot perturbation tasks or lose to simple baselines. It proposes standardized descriptions of model limits for scientists and agents rather than a new predictive benchmark.
- **New:** Makes the model boundary, not nominal model scale or task list, the unit of reporting and connects model cards to tool-using scientific agents.
- **Bad:** No new model, dataset, or prospective experiment; the five-part framework is broad and boundary reporting remains partly qualitative unless tied to calibrated OOD tests.
- **AIVC value/idea:** Build an AIVC knowledge-boundary registry indexed by donor ancestry, diagnosis, cell type, developmental state, perturbation class, dose, time, assay, and spatial support distance. Couple each prediction to support-distance and uncertainty estimates and enforce abstention outside validated cells of this matrix.

## 5. PDO Drug-Screening Resource — SAVE
**Citation:** Zhu Y, Marlor K, Lavelle V, Brettin TS, Sacco M, Siniscalchi C, Raeder HW, Weil RM, Stevens RL. *PDO Drug Screening Data for Evaluating and Training AI Drug Response Prediction Models.* arXiv:2611.15769v1, 2026. https://arxiv.org/abs/2611.15769v1

- **Problem:** Drug-response models trained on immortalized cell lines face a large domain shift when applied to patient tumors.
- **Method/result:** Releases patient-derived organoid response data with multi-omic PDO features and drug features, evaluates public DRP models under cell-line-only, pooled cell-line+PDO, and cell-line-pretraining/PDO-fine-tuning regimes, and audits consistency across laboratories and assay technologies. The paper exposes code and data; one described 3D high-content assay includes two colorectal cell lines and four PDO models with seven-dose compound series.
- **New:** Treats patient-derived and cross-laboratory transfer as the benchmark target rather than testing only within cell-line collections.
- **Bad:** It is a resource/evaluation study rather than a new virtual-cell method. PDO viability is a coarse bulk phenotype, cancer organoids omit many native tissue interactions, and the explicitly described new PDO panel is small; conclusions do not transfer directly to single-cell neural disease modeling.
- **AIVC value/idea:** Copy the domain-shift design, not the cancer model: pretrain on large public perturbation atlases, adapt on a small donor-derived neural system, then evaluate only on held-out donors/labs with assay harmonization and a no-adaptation baseline.
