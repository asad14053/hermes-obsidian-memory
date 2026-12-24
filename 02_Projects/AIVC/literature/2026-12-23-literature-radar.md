---
tags: [AIVC, literature-radar, perturbation, spatial-transcriptomics, regulatory-genomics, benchmarking]
date: 2026-12-23
previous_radar: 2026-12-21
---

# AIVC Literature Radar — 2026-12-23

Coverage: records newly posted/submitted after the 2026-12-21 10:02 UTC radar through 2026-12-23 10:01 UTC. Searches covered arXiv, bioRxiv, perturbation prediction, single-cell foundation models, GRNs, spatial/multimodal models, causal biology, and schizophrenia/DLPFC. Deduplicated against prior radar sessions and [[2026-12-21-literature-radar]]. Five records met the relevance bar.

## 1. Pooled Gaussian Models for Single-Cell Inference and Prediction — READ NOW

**Citation:** Oakes CG, Pachter L. *Pooled Gaussian Models for Single-Cell Inference and Prediction.* bioRxiv 2026.12.18.775337v1 (posted 2026-12-21). https://doi.org/10.64898/2026.12.18.775337

- **Research problem:** Predict single and combinatorial drug/CRISPR responses, including entirely unseen perturbations, without opaque, expensive deep models.
- **Method:** PING learns disjoint nonnegative gene programs, estimates condition effects in a shared Gaussian program space, shrinks noisy perturbation effects toward zero, predicts pairs by a shared retention factor plus perturbation-specific corrections, and extrapolates unseen drugs/genes from molecular-fingerprint or GO similarity.
- **Key result:** Against 16 methods on a PBMC drug screen and two K562 CRISPR screens, PING was best on nearly every task and trained up to 100,000× faster. For drug pairs from singles, cosine similarity was 0.86 and RRMSE 0.49 versus 0.80/0.56 for the best comparator, scGen.
- **What is new:** One interpretable statistical model handles drugs, genes, combinations, and unseen perturbations while explicitly modeling measurement uncertainty.
- **What is bad:** Evaluation is limited to PBMC and K562 screens; program compression sacrifices gene-level resolution; Gaussian/additive correction assumptions may miss nonlinear state-specific mechanisms; dose interactions are additive and smoothness was tested on only two grids. It predicts distributions/programs, not causal GRN structure.
- **Why it matters for AIVC:** PING is now a mandatory baseline. A graph transformer is not publishable merely because it beats older neural methods; GeneBridge must add value beyond shrinkage, calibrated retrieval/similarity, and low-dimensional program composition under donor/context-held-out splits.
- **Future idea:** Build **PING-residual GeneBridge**: first predict the calibrated program response with PING, then let a signed perturbation graph transformer learn only reproducible gene-level and context-dependent residuals; test whether residual gains survive donor × cell type × perturbation holdouts.

## 2. Decoding context-dependent regulatory landscapes across cells, tissues and species — READ NOW

**Citation:** Zeng Z, Song X, Wang M, Mao S, Qiu X. *Decoding context-dependent regulatory landscapes across cells, tissues and species.* bioRxiv 2026.12.21.775554v1 (posted 2026-12-21). https://doi.org/10.64898/2026.12.21.775554

- **Research problem:** Infer cell-state-specific chromatin accessibility and noncoding variant effects where only RNA—often a targeted spatial panel—was measured.
- **Method:** Epione unifies 24 chromatin tools and adds eight sparse-data methods. ACESO maps RNA into a 512-dimensional ATAC-derived state, combines it with shared AlphaGenome sequence features, and uses state-conditioned readouts for 32-bp accessibility and optional expression prediction. Human training used 2,038,905 paired RNA/ATAC nuclei from 19 organs; a mouse model spans E7.5–E8.75 embryos.
- **Key result:** In 228,635 imaged fetal-heart cells, predicted eQTL responses recapitulated anatomy and localized trait variants to compartments; the model mapped regulatory elements across embryos and continuous endothelial states. Epione reproduced 87% of 483 tool-comparison criteria and had median 3.3× speed-up; new defaults improved doublet AUPRC (0.777 vs 0.723) and sparse-ATAC embedding AMI (0.709 vs 0.595 for LSI).
- **What is new:** A sequence × cell-state model can project regulatory variant effects into every spatial RNA-profiled cell, creating a predictive regulatory layer for virtual tissues rather than only imputing expression.
- **What is bad:** Most spatial chromatin and variant effects are model-derived, not experimentally measured in the same cells; the state encoder inherits scGPT/AlphaGenome training biases; fetal-heart and embryo demonstrations do not establish disease or perturbation-response accuracy; sequence attribution is not causal validation.
- **Why it matters for AIVC:** This suggests a stronger AIVC input than a generic PPI/GO graph: state-conditioned cis-regulatory edges and variant effects. For SCZ, RNA-defined DLPFC states could condition sequence-derived regulatory priors, but predictions need direct brain multiome/eQTL/CRISPR validation.
- **Future idea:** Create a **SCZ regulatory-state bridge**: condition AlphaGenome-like sequence features on donor/cell-state embeddings from DLPFC multiome, inject predicted variant→element→gene edges into GeneBridge, and evaluate held-out SCZ eQTLs plus SETD1A/noncoding perturbation responses.

## 3. Design limits on disease inference from integrated expression atlases — READ NOW

**Citation:** Yang Y-B, Wang L, Feng J-C, et al. *Design limits on disease inference from integrated expression atlases.* bioRxiv 2026.12.19.775430v1 (posted 2026-12-21). https://doi.org/10.64898/2026.12.19.775430

- **Research problem:** Can integrated atlases support disease-versus-healthy inference when cases and controls come from different studies?
- **Method:** Across 11 single-cell atlases, six brain cohorts, blood, CELLxGENE, and TCGA–GTEx, the study compares within-source disease effects with pooled-control and healthy-versus-healthy sham contrasts; tests linear, conventional ML, and deep integration; and uses incomplete-block design theory to calculate effective donor support (`neff`).
- **Key result:** Healthy donors from different laboratories differed at a median 43% of lung genes and 47% of brain genes at P<0.01. Pooled-control estimates aligned strongly with source effects (brain sham alignment 0.90) and weakly with within-source disease effects (A/C 0.17). Of CELLxGENE disease labels, 16% were not linked to healthy controls even indirectly; 60 COVID-19 patients among 2.28M cells had precision equivalent to roughly five cases and five controls. Null calibration reduced false calls from 3.7–47% to 0.05–3.2%.
- **What is new:** It turns a familiar batch-warning into a formal identifiability and effective-sample-size audit, showing why more cells or post hoc integration cannot recover a disease effect absent design overlap.
- **What is bad:** The within-source contrast is itself imperfect and cohort-specific; analyses focus largely on mean-expression contrasts; design-graph estimates require additive source effects; conclusions do not directly quantify perturbation prediction.
- **Why it matters for AIVC:** A disease AIVC must not learn “SCZ” from study identity. Donor/study-disjoint accuracy is insufficient if diagnosis is nested within source; source-matched controls and design-graph identifiability must be acceptance criteria before modeling.
- **Future idea:** Add a **design validity gate** to the SCZ AIVC: compute source–diagnosis connectivity and `neff`, train only estimable contrasts, use healthy-versus-healthy cross-bank predictions as a negative control, and reject models whose virtual disease effects align more with bank than within-bank SCZ effects.

## 4. ComFlow: an optimal transport framework for deciphering intra- and intercellular signaling landscapes in 2D and 3D tissue systems — SAVE

**Citation:** Xie MB, Zhu Y, Hu Y, et al. *ComFlow: an optimal transport framework for deciphering intra- and intercellular signaling landscapes in 2D and 3D tissue systems.* bioRxiv 2026.12.18.775275v1 (posted 2026-12-21). https://doi.org/10.64898/2026.12.18.775275

- **Research problem:** Infer which spatial ligand–receptor signals drive receiver-specific TF/target programs, including across serial 3D tissue sections.
- **Method:** Supervised collective optimal transport globally couples sender–receiver communication with receiver-specific intracellular TF/target profiles, imposing spatial constraints and competition among cells/signals; registration extends inference within and across sections.
- **Key result:** Across five human and mouse spatial datasets, ComFlow had higher concordance between inferred extracellular communication and intracellular signaling than four methods. It identified additional white-matter/ECM interactions in 3D cortex, desmoplastic tumor–stroma signals, and treatment/injury-associated network remodeling.
- **What is new:** Rather than scoring ligand–receptor coexpression alone, the optimization couples extracellular flow to an explicit downstream regulatory response and supports 3D tissue inference.
- **What is bad:** Concordance with prior-derived intracellular programs is not causal validation; results depend on ligand–receptor/TF–target databases, registration, spatial radius, and expression coverage; no prospective perturbation experiment shows that inferred signals cause the receiver response.
- **Why it matters for AIVC:** It offers a spatial-context module for the AIVC, but should be treated as hypothesis generation—not ground truth. It also exposes a clean architecture split: intracellular perturbation model plus tissue-level communication transport.
- **Future idea:** Couple GeneBridge’s intracellular response decoder to ComFlow-like neighborhood transport in SCZ DLPFC; test whether measured ligand blockade or spatially resolved perturbation data improve receiver-program prediction over cell-intrinsic and distance-only baselines.

## 5. 3D-SC-EG Profiler: integration of 3D chromatin and single-cell epigenomic profiles to define sub-population specific enhancer-gene regulatory interactions — SAVE

**Citation:** Graziano G, Salviato E, Buffa F, Ferrari F. *3D-SC-EG Profiler: integration of 3D chromatin and single-cell epigenomic profiles to define sub-population specific enhancer-gene regulatory interactions.* bioRxiv 2026.12.21.775735v1 (posted 2026-12-22). https://doi.org/10.64898/2026.12.21.775735

- **Research problem:** Identify plausible enhancer–gene pairs and the cellular subpopulations in which each interaction is active.
- **Method:** A supervised model combines hierarchical 3D chromatin contacts, genomic distance, and enhancer–promoter co-accessibility; single-cell accessibility then resolves population-specific activity.
- **Key result:** The method improved enhancer–gene pairing across complementary regulatory evidence and recovered coherent chromatin-organization and lineage-associated regulatory patterns; associated prior work reports AUROC around 0.85.
- **What is new:** It separates global enhancer–gene plausibility from subpopulation-specific activity while combining 3D genome structure with single-cell epigenomic variation.
- **What is bad:** The available abstract gives few benchmark sizes/effect estimates; 3D contact and co-accessibility indicate plausibility, not causal regulation; generalization across tissues and disease states is unclear; no perturbational validation is reported.
- **Why it matters for AIVC:** Enhancer→gene edges can make the graph biologically richer than gene-only PPI/GO priors, especially for noncoding SCZ risk. But unvalidated inferred edges should carry confidence and never be treated as fixed truth.
- **Future idea:** Build a confidence-weighted variant→enhancer→gene→program graph for SCZ, initialize edge priors from 3D-SC-EG/ACESO, and learn edge revisions from matched CRISPRi/eQTL perturbations; compare fixed-prior, learnable-prior, and no-prior transformers.

## Program implications

1. Make PING plus retrieval/calibration the baseline suite; report residual value added by the graph transformer.
2. Add design identifiability (`neff`, source-matched contrasts, sham healthy-vs-healthy tests) before any disease modeling.
3. Expand the AIVC graph from gene-only priors to confidence-weighted sequence/variant→enhancer→gene and spatial ligand→receptor→TF→target layers.
4. Keep inferred chromatin, enhancer, and communication edges probabilistic; require perturbational or multi-cohort validation before mechanistic claims.
