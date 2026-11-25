---
tags: [AIVC, literature-radar, perturbation-prediction, spatial-transcriptomics, GRN, GNN, counterfactual-modeling, evaluation]
date: 2026-11-11
previous_cutoff: 2026-11-09T10:04:19Z
screened_through: 2026-11-11T10:01:10Z
---

# AIVC Literature Radar — 2026-11-11

Compared with [[2026-11-09-literature-radar]] (low-rank decoder audit, CausalODE, scDisentangle, MUSS, CellCanon). These five were not previously reported. stMIND, PertVI, and scGPL were posted/submitted after the exact previous cutoff; The Delta Gap and scBIG++ were weekend submissions that became newly surfaced in the subsequent arXiv announcement window. Results are author-reported; scGPL states acceptance in *Bioinformatics*, while the others are preprints. No new schizophrenia-specific paper met the top-five threshold.

## 1. The Delta Gap — READ NOW
**Citation:** Gao J. *The Delta Gap: Cellular World Models for Perturbation Response Prediction Are Far Harder Than Global Correlation Implies.* arXiv:2611.10658v1, 2026. https://arxiv.org/abs/2611.10658v1

- **Problem:** Global transcriptome correlation is dominated by unchanged genes and can make perturbation predictors look accurate while missing the perturbation-specific response.
- **Method/result:** Evaluates response deltas rather than absolute expression, compares GEARS with trivial/linear baselines, uses random-walk graph smoothing and nearest-neighbor corrections, and introduces delta-aligned training. In Replogle K562, GEARS global Pearson was 0.977 but delta Pearson 0.076; a mean-training-delta baseline scored 0.267. Delta-aligned training raised delta Pearson to 0.179 (0.217 with kNN), and zero-shot K562-to-Norman A549 transfer reached 0.328 on 741 shared genes versus 0.156 for standard GEARS.
- **New:** Quantifies the “delta gap,” localizes much of the residual error to perturbation-representation geometry, and turns delta alignment into a trainable objective.
- **Bad:** One-author study; only GEARS is deeply audited, on two cell-line datasets and downsampled data. It does not test newer flow/transformer models, donors, disease tissue, or spatial contexts, and overlaps conceptually with earlier baseline/mode-collapse critiques.
- **AIVC value/idea:** Make delta-space metrics, unchanged-control/mean-delta/linear baselines, direction, amplitude, and support-distance calibration mandatory. Train the SCZ AIVC with a delta-aligned auxiliary loss and evaluate by donor × target × context holdout rather than global correlation.

## 2. stMIND — READ NOW
**Citation:** Li L, Wan L. *stMIND: Learning multiscale interaction dynamics from spatial-temporal transcriptomics.* arXiv:2611.12228v1, 2026. https://arxiv.org/abs/2611.12228v1

- **Problem:** Destructive spatial-transcriptomic time courses provide unmatched snapshots and do not reveal how intrinsic programs, local niches, long-range tissue context, migration, and proliferation jointly drive state change.
- **Method/result:** A neural SDE decomposes expression drift into intrinsic, local graph-difference attention, and nonlocal mean-field attention, while jointly evolving positions and population mass; joint expression-position OT and orthogonality regularization fit unmatched snapshots. It led short-horizon expression forecasts in axolotl brain regeneration (30 DPI W1/W2 2.287/2.386) and zebrafish development (18 hpf 2.179/2.265), improved joint anatomical fidelity versus spatial baselines, and raised axolotl Moran’s I to 0.586/0.749 versus 0.376/0.447 for global-only attention at 30/60 DPI.
- **New:** Explicitly partitions dynamically changing local and nonlocal interaction operators inside a continuous spatial virtual-cell model.
- **Bad:** Only two developmental/regenerative atlases; inferred OT trajectories and drift components are not lineage- or perturbation-identified. Orthogonality encourages decomposition but does not prove causal identifiability; the non-spatial variant or scIMF sometimes had lower marginal long-horizon expression error.
- **AIVC value/idea:** This is a strong blueprint for a spatial DLPFC AIVC. Decompose perturbation response into intrinsic, local-neighborhood, and nonlocal cortical-context operators, then validate with donor-held-out time courses, neighborhood perturbations, spatial-label permutations, and measured ligand/blockade experiments.

## 3. PertVI — READ NOW
**Citation:** Wang Y, Zhao Y, Li S, Yang D. *Disentangled generative modeling of single-cell perturbation responses across dynamic cellular states.* bioRxiv 2026.11.07.765083, posted 2026-11-10. https://doi.org/10.64898/2026.11.07.765083

- **Problem:** Treatment effects are confounded with mitotic phase, lineage/state progression, donor/batch variation, stress, and off-manifold toxicity in dynamic perturbation screens.
- **Method/result:** A structured deep generative model separates baseline mitotic phase, cellular state, batch, treatment shifts, and an orthogonal anomaly space; it jointly estimates treatment-driven state-composition changes and state-gated transcriptional effects. Simulations recovered weak effects; primary human CD8+/CD4+ chemical and genetic screens separated memory-precursor adjuvants from toxic phenocopies, resolved directional kinetics/biphasic rebounders, and suggested phenotype shifting is driven by state-specific impulses rather than broad response magnitude.
- **New:** Treats composition change, within-state response, and off-manifold toxicity as distinct perturbation outcomes in a dynamic system.
- **Bad:** Evidence is mainly simulation plus T-cell case studies; the abstract does not establish unseen-target/donor prediction against strong generative baselines. Latent disentanglement and “orthogonal” anomalies are model assumptions, not identified biological variables, and there is no neural/spatial validation.
- **AIVC value/idea:** Add a nuisance/state/anomaly factorization so SCZ rescue predictions cannot be driven by cell-cycle or toxic drift. Prospectively test whether the anomaly channel predicts viability and whether state-gated effects replicate across donors and iPSC differentiation stages.

## 4. scBIG++ — READ NOW
**Citation:** Ruan J, Qiao Z, Yang Z, Quan R, Yang Y. *scBIG++: Learning Across Genes and Cells to Predict Single-Cell Perturbation Responses.* arXiv:2611.11217v1, 2026. https://arxiv.org/abs/2611.11217v1

- **Problem:** HVG-only predictors omit pathway members, fixed gene modules ignore cell-state variation, and cell-wise encoding discards information in the source population.
- **Method/result:** Full-gene conditional flow matching uses shared gene windows, expression-adaptive soft submodules, cross-cell set attention, and a pooled source-population condition. Across six genetic/chemical settings (6,539–19,451 genes), held-out Norman doubles reached delta correlation 0.8937 versus 0.8544 for scBIG; program-response error fell 17.5% versus no SoftSub; the dominant program was recovered in 27/32 combinations; strict K562 transfer improved full-gene response correlation by 64.4% over scGPT.
- **New:** Connects state-adaptive gene programs to population-conditioned, whole-transcriptome generation rather than fixed GRNs or HVG-only prediction.
- **Bad:** Extension of ICML 2026 scBIG rather than a wholly new architecture; reported experiments are single-seed and use staged training on two 96-GB GPUs. Learned modules are co-expression structures, not causal GRNs, and gains are limited to established cell-line screens without donor/disease/spatial tests.
- **AIVC value/idea:** Use a shared SCZ gene-program scaffold with donor/cell-state-adaptive memberships and population context, but compare against HVG, fixed-module, pure-transformer, static-GRN, and linear delta baselines under donor/target/context holdouts.

## 5. scGPL — SAVE
**Citation:** Li H, Qi J, Cui Y, Zheng Y, Huang J. *Bridging Graph and Pairwise Learning for Gene Regulatory Network Inference from scRNA-seq Data.* arXiv:2611.13801v1, 2026; accepted in *Bioinformatics*. https://arxiv.org/abs/2611.13801v1

- **Problem:** Whole-graph GNNs overfit one incompletely labeled GRN, while independent TF–target classifiers ignore global topology and regulatory intermediates.
- **Method/result:** A dual branch combines a global GNN with a pairwise Transformer and importance-guided local subgraph sampler; multiscale fusion predicts TF–target links. Across seven benchmark datasets it reports state-of-the-art performance, up to 13.7% over the strongest baseline, with literature-supported high-confidence missing edges.
- **New:** Trains on abundant TF–target pairs while preserving global and pair-specific subgraph context, a useful compromise between graph and pairwise learning.
- **Bad:** Observational scRNA plus incomplete prior edges cannot establish causal direction; degree/co-expression-guided sampling may reinforce hub and annotation bias. Random edge splits can leak topology, literature-supported examples are post hoc, and no held-out perturbation, donor, or disease-context response prediction is shown.
- **AIVC value/idea:** Use scGPL only as a candidate-edge generator or graph encoder. Test whether its edges improve held-out perturbation deltas beyond pairwise expression, static-GNN, rewired-graph, degree-matched, and perturbation-derived causal graphs in DLPFC-relevant cells.
