# AIVC Literature Radar — 2026-12-02

Cutoff: after the 2026-11-30 10:04 UTC radar. Deduplicated against prior radar session history; none of these titles had been reported. CARD and scPrior were posted later on 2026-11-30; PerturbAlign and COMET were posted 2026-12-01; TusoAI was posted 2026-12-02. All are unreviewed preprints; results are author-reported.

## 1. PerturbAlign — READ NOW

- **Citation:** Deng J, Liu D, Zhang L. *PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs.* arXiv:2612.01864v1 (2026).
- **URL:** https://arxiv.org/abs/2612.01864v1
- **Problem:** Cell-as-sequence LLMs are often trained on arbitrary control–response cell pairs even though destructive assays provide unpaired populations.
- **Method:** Confidence-gated balanced Dynamic Matching updates supervised targets; multi-reference GRPO scores each rollout against several condition-matched responses rather than one fixed pseudo-pair.
- **Key result:** Across sci-Plex3 and LINCS L1000 OOD-cell/OOD-perturbation splits, PerturbAlign improved Kendall correlation by 8.7 percentage points and reduced MMD by 0.074 on average versus random-pairing SFT. On sci-Plex3, multi-reference GRPO raised Kendall from 47.7% to 58.2% for OOD-cell and 48.5% to 58.4% for OOD-perturbation.
- **New:** Aligns autoregressive supervision with the set-valued response actually observed in perturbation assays.
- **Bad:** Evaluated on only one single-cell chemical screen plus bulk L1000; profiles are top-200 gene sequences, losing full-count magnitude. CellOT/scGen retained better sci-Plex3 distributional distances, and there is no donor-held-out, genetic VCC, spatial, or prospective validation.
- **AIVC implication:** Do not create fictitious cell-level counterfactual pairs. Population/set-level supervision should be a design requirement even if the final backbone is a graph transformer rather than an LLM.
- **Future idea:** Train the Biology + Perturbation Graph Transformer with multi-reference, condition-level rewards over donor-stratified response sets and compare against OT/set baselines on effect, distribution, and calibration metrics.

## 2. CARD — READ NOW

- **Citation:** Fan L, Wang Y, Yin C, et al. *CARD: causal representation and continuous dynamics for generalizable cellular perturbation response prediction.* bioRxiv 2026.11.26.769387v1; posted 2026-11-30.
- **URL:** https://doi.org/10.64898/2026.11.26.769387
- **Problem:** Systematic variation hides perturbation-specific effects, while endpoint models do not represent how interventions reshape states.
- **Method:** A rectified-flow generator conditioned on initial state, target-gene semantics, and local causal-regulatory context models a continuous control-to-perturbed trajectory; drug effects are transferred through drug-associated gene proxies.
- **Key result:** The authors report consistent gains over established models across five datasets for single-gene, dual-gene, and unseen perturbations, improved recovery of perturbation-specific effects across cell-cycle phases, and identification of regulators of disease-associated transitions.
- **New:** Couples a local regulatory representation with continuous perturbation dynamics and explicitly tests resistance to systematic cell-cycle variation.
- **Bad:** The abstract gives no effect sizes. A path interpolated between destructive endpoint samples is not an observed temporal mechanism, and a learned “causal” context is not causal-edge validation. Donor, spatial, intervention-fidelity, and prospective rescue evidence are absent.
- **AIVC implication:** This is a close architectural competitor to a Biology + Perturbation Graph Transformer and should be benchmarked directly, especially on perturbation-specific residuals rather than global expression.
- **Future idea:** Condition a residual flow on a signed, reliability-weighted graph, then separately score response prediction, true temporal interpolation, and perturbation-validated edge recovery in SCZ neural cells.

## 3. COMET — READ NOW

- **Citation:** Chatterjee S, Canter E, Shi L, et al. *COMET: Inferring Cell-State Transitions and Gene Regulatory Networks from Unpaired Single-Cell Multiomics.* bioRxiv 2026.11.30.770306v1; posted 2026-12-01.
- **URL:** https://doi.org/10.64898/2026.11.30.770306
- **Problem:** Infer direction of cell-state transitions and continuously varying GRNs when RNA and ATAC are measured in different cells.
- **Method:** Uses graph-based progression with an ATAC-selected origin, accessibility–expression residuals as a chromatin-priming direction signal, and motif-constrained sparse masked-expression reconstruction for cell-specific GRNs; the GRN also tilts trajectory orientation.
- **Key result:** Across diverse biological transitions, the authors report biologically coherent directions and fate-associated regulatory programs from unpaired RNA/ATAC snapshots.
- **New:** Jointly couples trajectory direction, chromatin priming, and continuously varying cell-specific GRNs instead of estimating a static graph after trajectory inference.
- **Bad:** No quantitative effect sizes appear in the abstract. Direction depends on inferred origins and chromatin-priming assumptions; reconstruction and motif support establish plausibility, not causal orientation. No perturbation ground truth or prospective intervention validation is reported.
- **AIVC implication:** A fixed universal GRN is likely too crude; the graph prior should vary by donor, state, disease, and trajectory position while remaining explicitly uncertain.
- **Future idea:** Infer COMET-like state-specific RNA–ATAC graphs in control and SCZ neural trajectories, feed them as soft graph priors, and validate edge direction using held-out CRISPR perturbations rather than expression reconstruction.

## 4. scPrior / scPFN — SAVE

- **Citation:** Flotho P, Piening M, Rani P, Flotho M, Keller A. *scPrior: a domain-specific prior boosts single-cell analysis from few labels across studies and species.* bioRxiv 2026.11.29.770017v1; posted 2026-11-30.
- **URL:** https://doi.org/10.64898/2026.11.29.770017
- **Problem:** Large experimental single-cell pretraining corpora are noisy, label-poor, and expensive, while new studies often have only a few labeled examples.
- **Method:** Random hierarchical expression models generate synthetic biological and technical variation without persistent gene identities; a prior-fitted network interprets each gene from supplied context and operates on raw counts without gene selection.
- **Key result:** With 100 labeled cells per type, scPFN reached 91.0% cross-species accuracy versus 83.8% for TranscriptFormer; scPrior fine-tuning added 2.5 points to TabICLv2 with ten-cell support; zero-task-specific-training ROSMAP donor classification reached AUROC 0.745.
- **New:** A lightweight synthetic prior beat or matched large experimental-data foundation models in few-shot transfer without memorizing gene identities.
- **Bad:** The demonstrated tasks are annotation and phenotype classification, not intervention response. Random hierarchy priors may omit real pathway topology, dose, combinations, niche propagation, and donor-specific causal structure; 100 labels per type is not zero-shot.
- **AIVC implication:** Scale of real-cell pretraining is not automatically the best inductive bias. Synthetic task distributions may be a cheaper route to adaptation and uncertainty.
- **Future idea:** Build a perturbation-PFN prior over synthetic donor baselines, graph topologies, assay noise, doses, and additive/non-additive interventions, then test few-shot adaptation to held-out SCZ donors and targets.

## 5. TusoAI for computational biology — READ NOW

- **Citation:** Turcan A, Dorans E, Kwon J, et al. *Towards automated development of computational biology methods.* bioRxiv 2026.12.01.770660v1; posted 2026-12-02.
- **URL:** https://doi.org/10.64898/2026.12.01.770660
- **Problem:** Automate method development across repository-scale code and heterogeneous biological data rather than optimize a short script alone.
- **Method:** Literature-grounded knowledge trees guide iterative joint code-and-data search, model diagnosis, empirical updating, and diversity-preserving candidate selection; Biomni expands this to natural-language setup.
- **Key result:** Across nine single-cell/spatial benchmarks, methods developed for about $10 improved predictive performance by 4.3–40.6% and efficiency by 4.9–59.8× over prior methods. For unseen-gene perturbation prediction, its CPU ensemble of nine gene embeddings improved performance by up to 32.17% across 27 metrics.
- **New:** Repository-scale joint optimization over algorithms and auxiliary biological datasets, with direct single-cell, spatial, and unseen-perturbation evidence.
- **Bad:** Strong benchmark optimization can exploit evaluator quirks, data leakage, metric multiplicity, or researcher degrees of freedom; heterogeneous relative improvements do not prove one general algorithm or biological mechanism. Independent reproduction and truly sealed prospective biological evaluation remain necessary.
- **AIVC implication:** This could accelerate the AIVC search loop, but the evaluator and holdout design become the scientific core; an agent will optimize whatever weakness they contain.
- **Future idea:** Use a TusoAI-style search only inside cross-validation while sealing donor × diagnosis × perturbation × spatial-context blocks and requiring improvements over BiPert/RELAY/GAIN across prespecified effect, distribution, calibration, and causal-audit metrics.

## Program implication

The immediate design changes are: treat perturbation outcomes as sets rather than fictitious paired cells; compare directly with CARD-style graph-conditioned flows; make the regulatory graph state-specific and soft rather than fixed; explore synthetic-prior few-shot adaptation; and automate search only behind a preregistered, sealed evaluation wall. PerturbAlign, CARD, and COMET are immediate methodological reads; scPrior is a strategic pretraining alternative; TusoAI is an R&D-process paper whose main lesson is that evaluator design is part of the method.
