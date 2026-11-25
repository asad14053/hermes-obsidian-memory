---
tags: [AIVC, literature-radar, perturbation-prediction, combinatorial-perturbation, causal-identifiability, donor-modeling, schizophrenia, blood-brain-barrier]
date: 2026-11-23
previous_radar: 2026-11-20
---

# AIVC Literature Radar — 2026-11-23

Compared with [[2026-11-20-literature-radar]] and exact-title searches of prior radar session history. These five titles were not previously reported. GAIN is a new v1 posted 2026-11-23; CIRCE, scPACE, and the BBB study were posted 2026-11-20. The causal-edge benchmark is a materially revised v2 posted 2026-11-20, not a new v1. All are unreviewed preprints; results below are author-reported.

## 1. GAIN — READ NOW

**Citation:** An S, Gong Q, Cao K. *Population-level learning of non-additive effects enables accurate and efficient prediction of combinatorial perturbation responses.* bioRxiv 2026.11.20.768136v1; posted 2026-11-23. https://doi.org/10.64898/2026.11.20.768136

- **Problem:** Deep and foundation models often fail to beat measured-single additivity for combinatorial perturbations.
- **Method:** Predict pseudobulk combination response as measured single A + measured single B + a learned population-level interaction residual.
- **Key result:** Across three genetic/drug combination datasets, GAIN beat additive and cell-level models across reported splits/metrics while training 3–64× faster; in leukemia CRISPR data it recovered differentiation synergy and FACT-associated dampening.
- **New:** Makes deviation from additivity—not full cell-level generation—the explicit target.
- **Bad:** Requires measured constituent singles; pseudobulk discards response heterogeneity; the abstract gives no donor-, disease-, spatial-, or uncertainty-generalization result.
- **AIVC relevance:** A necessary baseline and likely interaction head. A complex Biology + Perturbation Graph Transformer is not justified unless it beats this decomposition under donor-held-out neural tests.
- **Idea:** Add a donor- and cell-state-conditioned interaction residual to measured/cross-fitted single effects, then compare against GAIN, sum-of-singles, and the full graph transformer on SCZ neural co-cultures.

## 2. Causal-edge benchmark v2 — READ NOW

**Citation:** Zhang Z, Jia L, Pan Y, Zhao H. *Trajectory fit alone does not identify causal edges: a white-box masked ODE benchmark for trans-omics digital twins of drug action mechanisms.* bioRxiv 2026.09.22.753490v2; posted 2026-11-20. https://doi.org/10.64898/2026.09.22.753490

- **Problem:** Whether accurate trajectory fitting identifies intervenable causal edges.
- **Method:** White-box masked ODE over 2,106 transcript/protein/phosphosite/metabolite species and 4,912 ground-truth semi-synthetic edges, with controlled observation/optimization budgets and knockout audits.
- **Key result:** Even noise-free, complete, dense data gave near-chance cold-start edge AUROC 0.48–0.53, versus 0.94–0.99 for an unattainable oracle initialization. Endpoint-sign accuracy was 67.9% for one-hop non-convergent effects but 33.3% for two-hop effects.
- **New:** Separates trajectory fit, structural edge recovery, and intervention fidelity with a per-prediction confidence grading scheme.
- **Bad:** One mouse-liver topology, semi-synthetic matched-form generator, limited baselines/optimization, and hub-biased knockout battery; not direct evidence about transformers or neural tissue.
- **AIVC relevance:** Direct warning against calling attention/GRN edges mechanistic because predictions fit. The program needs edge-recovery and intervention audits distinct from transcriptomic prediction.
- **Idea:** Build a SCZ neural mini-universe with known simulated and experimentally verified edges, then benchmark graph recovery, one-/two-hop intervention fidelity, and prediction accuracy separately.

## 3. CIRCE — READ NOW

**Citation:** Hutchins NT, Maffa S, Lu C, Li P. *Combinatorial perturbation structure enables graded inference of signaling activity by CIRCE.* bioRxiv 2026.11.19.767979v1; posted 2026-11-20. https://doi.org/10.64898/2026.11.19.767979

- **Problem:** Discrete perturbation labels ignore continuous cell-to-cell variation in pathway activity.
- **Method:** Encode perturbation combinations as binary vectors and replace one-hot targets with a Boltzmann label distribution that decays with Hamming distance; infer input identity and strength without dose-resolved labels.
- **Key result:** The structured labels preserved classification accuracy, improved calibration, and recovered graded signaling activities in engineered and natural tissues; intermediate scores mainly reflected biological state ambiguity rather than model ignorance.
- **New:** Uses combinatorial design itself as ordinal/graded supervision.
- **Bad:** The abstract supplies no quantitative effect sizes or external prospective benchmark; Hamming distance assumes perturbations contribute symmetrically, and response ambiguity is not the same as calibrated epistemic uncertainty.
- **AIVC relevance:** Perturbation tokens should encode graded/compositional structure rather than flat IDs, but biological magnitude and model confidence must remain separate outputs.
- **Idea:** Learn pathway-aware distances among SCZ-risk perturbations and train an ordinal activity head alongside expression prediction; validate against measured dose series and held-out combinations.

## 4. scPACE — SAVE

**Citation:** Bao J, Lai H-Y, Cuoco MS, van Velthoven CTJ, Travaglini KJ, Gabitto MI. *scPACE: A Personalized Autoencoder for Cell Evolution in Single-Cell Transcriptomics.* bioRxiv 2026.11.19.767173v1; posted 2026-11-20. https://doi.org/10.64898/2026.11.19.767173

- **Problem:** Cohort scRNA-seq mixes within-cell and between-donor variation, and some donors lack cell types.
- **Method:** Hierarchical personalized VAE with cell embeddings, supervised nested cell state, cell-type-specific aggregation to donor state, missing-cell-type imputation, and confidence estimates.
- **Key result:** In 12 simulated cohorts, donor Pearson r=0.838, cell-state r=0.903, and cell-type imputation accuracy=0.981; on 865,012 mouse visual-cortex profiles, query donor age r=0.942, maturity-proxy r=0.919, and class accuracy=0.977.
- **New:** Jointly models cell and donor phenotypes rather than pseudoreplicating donor labels across cells.
- **Bad:** The real cell-level target is an expression-derived marker score, not an independent phenotype; mouse development is not perturbation response or disease transfer; VAE disentanglement is not causal.
- **AIVC relevance:** Donor is a modeling level, not merely a covariate. This is useful scaffolding for donor-held-out SCZ AIVC representations and uncertainty.
- **Idea:** Add perturbation and spatial-niche states nested within donor; test whether donor-specific baselines improve held-out response prediction without leaking donor labels.

## 5. 22q11.2 BBB schizophrenia study — SAVE

**Citation:** Smith FM, Anderson SA, Alvarez JI. *Structural and Metabolic Insufficiency of the Blood-Brain Barrier Is Associated with Schizophrenia Penetrance.* bioRxiv 2026.11.18.767669v1; posted 2026-11-20. https://doi.org/10.64898/2026.11.18.767669

- **Problem:** Why schizophrenia penetrance differs among people with 22q11.2 deletion syndrome.
- **Method:** iPSC-derived BBB-like cells from controls, 22qDS without schizophrenia, and 22qDS with schizophrenia; oxygen-consumption, ionic-flux/barrier, junction/cytoskeletal, RNA-seq, and enrichment assays.
- **Key result:** 22qDS+SZ iBBB had substantially reduced oxygen consumption, while 22qDS−SZ retained control-like barrier resistance and stronger tight-junction/cytoskeletal features, consistent with a protective metabolic/structural compensation program.
- **New:** Places schizophrenia penetrance partly in neurovascular barrier compensation rather than neuron-only biology.
- **Bad:** Small-group iPSC disease model; association does not establish causality or generalize from 22qDS to idiopathic SCZ; BBB-like differentiation can be protocol-sensitive, and no perturbational rescue is reported here.
- **AIVC relevance:** A neuron-only DLPFC virtual cell may omit a disease-relevant endothelial axis. A neurovascular-unit module could create a stronger SCZ and K99 niche.
- **Idea:** Perturb mitochondrial, junction, and adhesion regulators in patient-derived endothelial–astrocyte–neuron co-culture, then test whether a multimodal AIVC predicts barrier and transcriptomic rescue across donors.

## Program implication

The strongest combined lesson is restraint plus hierarchy: use additive-plus-residual baselines before complex graph models; separate state ambiguity from epistemic uncertainty; model donors explicitly; audit causal edges independently of trajectory fit; and consider neurovascular cells in the SCZ system. The immediate benchmark addition is GAIN. The immediate evaluation addition is the white-box intervention audit.
