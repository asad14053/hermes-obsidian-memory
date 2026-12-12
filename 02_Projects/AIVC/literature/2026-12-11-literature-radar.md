---
tags: [AIVC, literature-radar, perturbation-prediction, spatial-transcriptomics, multimodal, uncertainty]
date: 2026-12-11
previous_radar: 2026-12-09
---

# AIVC Literature Radar — 2026-12-11

Coverage: new arXiv listings after the 2026-12-09 10:00 UTC radar, including papers submitted 9–10 December and announced afterward. Deduplicated against the 2026-12-09 radar note/session (Small-Model, SpatialCausal, Laminar, MILCS, differential-geometry GRNs) and the 2026-12-07 note/session (measurement allocation, Zo-1, ground-truth audit, CrispyDrug, CellFluent). No new schizophrenia-specific paper met the methodological bar. All results below are author-reported; CIDER reports acceptance to AAAI 2027, while the others are arXiv preprints.

## 1. PerturbScope — READ NOW

**Citation:** Yang H, Su R. *PerturbScope: A Teacher-Audited Multi-Agent System for Single-Cell Perturbation Prediction.* arXiv:2612.15571v1 (2026). https://arxiv.org/abs/2612.15571v1

- **Research problem:** Predict transcriptional effects of entirely unseen compounds when fingerprints alone omit mechanism, target, pathway, and pharmacology.
- **Method:** Chemist, Pharmacologist, and Cartographer agents based on Qwen3.5-9B construct a typed Drug Knowledge Capsule; GPT-5.5 audits it field by field. A small prior-plus-residual model combines the audited capsule with fingerprints, matched-control expression, dose, and duration to predict a 3,000-gene pseudobulk delta. Language models are isolated from treated expression, labels, folds, and metrics.
- **Key result:** Held-compound DEG-delta Pearson was 0.3544 on SciPlex3, 0.3972 on MCFT2020, and 0.8444 on LT2023, versus the strongest listed comparators at 0.3075, 0.2528, and 0.8348. On a common SciPlex3 ablation, removing the capsule reduced Pearson from 0.3884 to 0.3573.
- **What is new:** Treats unseen-drug prediction as a semantic cold-start problem and keeps the external knowledge prior inspectable and upstream of numerical prediction.
- **What is bad:** The capsule gain is modest on SciPlex3 and tiny on LT2023; the system uses expensive proprietary teacher auditing, historical training seeds were not fully recorded, and it predicts pseudobulk RNA rather than donor-level single-cell distributions, spatial propagation, or function. Literature knowledge can also encode benchmark-era information without being label leakage.
- **Why it matters for AIVC:** This is a concrete way to combine literature/knowledge evidence with a graph-transformer predictor without allowing an LLM to see outcomes. It complements, rather than replaces, the retrieval baselines emphasized in the previous two radars.
- **Future idea:** Build auditable evidence capsules for SCZ risk genes and compounds—target, pathway, brain-cell expression, BBB evidence, genetic support, and uncertainty—then use them only as priors for a donor-held-out residual perturbation model and ablate each evidence field.

## 2. Task adaptation and context-specific regulatory effects — READ NOW

**Citation:** Datta N, Arefeen A, Shatabda S, Rahman MS. *Task Adaptation Preferentially Improves Shared Regulatory-Effect Prediction in Genomic Language Models.* arXiv:2612.15732v1 (2026). https://arxiv.org/abs/2612.15732v1

- **Research problem:** Determine whether genomic-language-model adaptation improves experimentally measured sequence effects, especially effects that differ by cellular context rather than effects shared across contexts.
- **Method:** Fine-tunes DNABERT-2 and NT-100M under leakage-controlled enhancer/variant splits and compares them with strong frozen, reverse-complement, multilayer, nonlinear, k-mer, and scratch-CNN controls; replicates the shared-versus-differential test with GENERATOR-v2 and HyenaDNA.
- **Key result:** DeepSTARR Pearson rose from 0.542 to 0.677 for developmental enhancers and 0.609 to 0.773 for housekeeping enhancers. For HepG2/K562 mutation effects, DNABERT-2 improved the shared component from 0.301 to 0.371 but the context-difference component fell from 0.142 to 0.136; NT-100M showed the same asymmetry (shared 0.280→0.299, difference 0.135→0.108).
- **What is new:** Decomposes adaptation gains into shared regulatory biology versus the context-specific contrast that disease-focused AIVCs actually need.
- **What is bad:** Enhancer assays and two cancer cell lines are far from donor-diverse brain cells; context-specific correlations remain weak, and the paper does not model trans regulation, cell-state distributions, or perturbation propagation.
- **Why it matters for AIVC:** It exposes a central failure mode: strong aggregate performance can come from shared regulatory effects while SCZ-, donor-, cell-type-, or stimulation-specific effects remain unlearned or worsen.
- **Future idea:** Factor the SCZ AIVC output into a shared perturbation program plus donor/cell-type/disease residual, and require both heads to pass sealed donor × cell type × perturbation evaluation rather than reporting only aggregate response accuracy.

## 3. CIDER — READ NOW

**Citation:** Peng J, Wu T, Cai W. *CIDER: Progressive Cell-Conditioning for Drug Synergy Prediction.* arXiv:2612.14516v1 (2026); accepted AAAI 2027. https://arxiv.org/abs/2612.14516v1

- **Research problem:** Predict whether a drug pair is synergistic in a particular cell context when molecular and knowledge-graph evidence are encoded in separate views.
- **Method:** Treats the target cell as a persistent conditioning variable: it reprograms drug features within molecular and KG views, then uses a cell-anchored summary for gated cross-view evidence exchange with token/instance alignment and consistency regularization.
- **Key result:** CIDER led all reported transductive metrics: DrugCombDB ACC/AUC/AUPR 0.8900/0.9517/0.9513 and OncologyScreen 0.9013/0.9593/0.9542. Gains over the strongest baseline were 1.62–3.19 percentage points; cross-view conditioning added 1.16 and 1.64 ACC points over dual-view intra-conditioning. The paper also reports superiority in drug-, cell-, and joint-cold-start settings.
- **What is new:** Cellular context conditions both representations and their interaction instead of being appended once or fused late.
- **What is bad:** The primary results are synergy classification on cancer cell lines; cold-start tables require careful split/leakage auditing, KG overlap may help identify drugs rather than mechanisms, and there is no single-cell response distribution, donor transfer, prospective experiment, or functional SCZ endpoint.
- **Why it matters for AIVC:** It suggests that donor/disease/cell-state context should persist through perturbation, GRN, spatial, and multimodal branches—not enter as a final covariate. This is a useful architecture principle, not evidence that a large graph transformer is necessary.
- **Future idea:** Use an SCZ donor-state token to condition gene-graph attention, spatial-neighborhood messages, perturbation embeddings, and cross-view fusion, then compare against simple context-specific affine modulation and late fusion under double-OOD holdouts.

## 4. MG-CAR-NB — SAVE

**Citation:** Abed A. *Morphology-Guided Conditional Autoregressive Negative Binomial Models for Predicting Spatial Gene Expression from Histology.* arXiv:2612.16184v1 (2026). https://arxiv.org/abs/2612.16184v1

- **Research problem:** Predict spatial count expression from histology while accounting for neighboring spots, tissue boundaries, overdispersion, and predictive uncertainty.
- **Method:** Negative-binomial regression with library-size offset and image covariates plus a proper CAR spatial random effect; graph-edge weights decay with distances between neighboring Phikon embeddings, with a nested distance-only CAR baseline and Laplace marginal-likelihood fitting.
- **Key result:** In 22 prostate Visium sections, spatial models raised held-out Pearson from at most 0.594 to 0.708 under random spot holdout and from 0.540 to 0.638 under block holdout, with calibrated intervals. Morphology weighting itself added only about 0.0008 Pearson, although it improved likelihood in 18/22 random-holdout and 17/22 block-holdout sections. Simulated boundary error improved by up to 13.5%.
- **What is new:** A count-aware, calibrated spatial baseline in which morphology changes edge strength and distance-only smoothing is explicitly nested.
- **What is bad:** Most gain comes from ordinary spatial smoothing, not morphology; evidence is 22 sections from two prostate-cancer patients, 20 selected genes per section, one image encoder, and within-section prediction. Whole-region gains are inconsistent, and no perturbation or causal claim is supported.
- **Why it matters for AIVC:** A graph transformer must beat CAR/count/spatial-smoothing baselines under donor and blocked-region holdouts. Otherwise apparent spatial intelligence may be interpolation from measured neighbors.
- **Future idea:** Benchmark a negative-binomial CAR residual head against GAT/graph-transformer heads in DLPFC using donor-held-out cortical-layer blocks and report calibration, not only correlation; allow morphology or cell-state similarity to modulate edges only if it adds beyond distance.

## 5. ADAPT phenotype-screening policy — SAVE

**Citation:** Lim J, Kim K, Lee J, Park S, Han Y, Choi E, Liao KYY, Lee HJ, Kim NJ. *ADAPT: Aggregate, Defer, and Align for Reliable Phenotype Screening under Treatment and Experiment Shift.* arXiv:2612.16337v1 (2026). https://arxiv.org/abs/2612.16337v1

- **Research problem:** Under unseen-treatment and experiment shifts, decide whether to classify a Cell Painting phenotype, acquire more replicate wells, or defer for re-measurement.
- **Method:** A 6 KB logistic model on released RxRx2 embeddings, replicate-well aggregation, plate/control centering, and nested confidence-based selective prediction across 37 held-out HUVEC stimuli.
- **Key result:** Base balanced accuracy was 0.442. Under treatment shift, averaging six wells added 0.049 and deferral improved accepted-sample BA by 0.100 at 53% coverage. Three wells plus deferring the least-confident quarter matched six-well accepted accuracy with about half the imaging. Under experiment shift, aggregation/deferral lost much of their benefit; untreated-control centering reduced balanced-error–coverage area by 0.059 and restored a selective operating point.
- **What is new:** Frames prediction, replicate allocation, normalization, and abstention as one operational policy rather than one forced label per condition.
- **What is bad:** Absolute discrimination is low; chemokine and angiogenic groups remain nearly indistinguishable. It uses one endothelial Cell Painting resource and pretrained embeddings, with no transcriptomic, neuronal, donor, mechanism, or prospective validation.
- **Why it matters for AIVC:** A useful AIVC should know when to abstain and recommend another replicate or orthogonal assay. This extends the Zo-1/reliability lesson from the 2026-12-07 radar into multimodal experimental design.
- **Future idea:** Train an SCZ screening policy that chooses among accept, add donor/replicate, acquire spatial or electrophysiology data, or abstain, optimizing prediction error against experimental cost under laboratory-held-out calibration.

## Program implication

The new literature sharpens five design rules: use inspectable semantic priors for unseen perturbations; score context-specific residuals separately from shared effects; condition every modality and interaction on donor/disease state rather than appending context once; require graph modules to beat calibrated spatial-count baselines under blocked/donor holdouts; and make abstention plus measurement acquisition an explicit AIVC output. None of these papers validates schizophrenia biology, so SCZ/DLPFC evidence and prospective functional assays remain the differentiating scientific contribution.
