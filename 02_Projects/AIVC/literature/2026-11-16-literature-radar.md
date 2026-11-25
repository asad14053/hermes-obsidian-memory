---
tags: [AIVC, literature-radar, spatial-perturbation, multimodal-single-cell, graph-neural-network, flow-matching, tRNA, cross-species, optimal-transport]
date: 2026-11-16
previous_cutoff: 2026-11-13T10:01:11Z
screened_through: 2026-11-16T10:01:21Z
---

# AIVC Literature Radar — 2026-11-16

Compared with [[2026-11-13-literature-radar]] (SpaAxFormer, CellVocal, SCALEMAP, Knowledge Boundaries, PDO Drug-Screening Resource) and searchable prior radar history. These five preprints were posted on bioRxiv after the previous cutoff, all on 2026-11-13, and were not previously reported. arXiv screening through 2026-11-16T10:01Z found no comparably relevant new paper. Results are author-reported and not peer reviewed. No new schizophrenia-specific paper met the threshold.

## 1. Perturb-Tags — READ NOW

**Citation:** Ghaemmaghami J, Lee KH, Jiang S, Zhao Y, Gadhvi G, Lu L, Wen M-C, Wang Y, Liu L, Cable D, Welch JD. *Spatial multi-omic profiling of non-autonomous transcriptomic and epigenomic responses to genetic perturbation.* bioRxiv 2026.11.12.766149, posted 2026-11-13. https://doi.org/10.64898/2026.11.12.766149

- **Research problem:** Dissociated Perturb-seq measures cell-autonomous responses but loses the tissue positions required to identify effects propagated to unperturbed neighbors.
- **Method:** Perturb-Tags gives nuclei spatial barcodes and jointly reads snRNA, guide identity, chromatin accessibility, and tissue position. The study perturbs ligands, receptors, and all expressed kinases in human embryoid bodies and trains a graph neural network to model perturbation effects on RNA and ATAC across the tissue.
- **Key result:** The screen found extensive non-autonomous responses, including distance-dependent loss of pathway activity after ligand knockdown, compensatory pathway activation, microenvironment-dependent receptor/kinase effects, and perturbation-induced changes in cell organization.
- **What is new:** It supplies spatially resolved, causal, multimodal training data for a tissue-level virtual cell rather than adding inferred neighborhoods to dissociated profiles after measurement.
- **What is bad:** The reported system is embryoid bodies, not mature human brain or disease tissue. The abstract gives no donor-disjoint or tissue-transfer test and no quantitative evidence that the GNN extrapolates to unseen targets or neighborhoods; spatial association after an intervention still does not by itself identify the molecular route of propagation.
- **Why it matters for AIVC:** This is the clearest experimental blueprint yet for the proposed Biology + Perturbation Graph model: nodes have intrinsic RNA/ATAC state, interventions hit selected nodes, and messages can be tested against measured neighbor effects.
- **Future research idea:** Build a SCZ cortical-assembloid Perturb-Tags study targeting risk-gene regulators plus ligand–receptor–kinase panels; train a multimodal graph transformer and evaluate held-out donors, targets, cell types, and spatial radii against intrinsic-only, rewired-neighborhood, and nonspatial transformer controls.

## 2. Graph-guided Flow Matching (GFM) — READ NOW

**Citation:** Liou H-Y, Sprang M, Selby DA, Grossmann G, Vollmer S, Riesgo-Ferreiro P, Gerbracht JV, Schroers B, Strilic B, Kim J. *Graph-guided flow matching enables biologically informed prediction at single-cell resolution.* bioRxiv 2026.11.12.766125, posted 2026-11-13. https://doi.org/10.64898/2026.11.12.766125

- **Research problem:** Exhaustive Perturb-seq is impossible, so models must predict full response distributions for unseen single and combinatorial interventions.
- **Method:** Combines biological knowledge graphs with latent flow matching, a Gaussian source, classifier-free guidance, and condition-specific optimal-transport couplings to generate post-perturbation single-cell transcriptomes.
- **Key result:** Across large Perturb-seq datasets, the authors report better unseen-single-gene prediction than a strong linear baseline and current deep models, up to 30× faster training, robustness under reduced training data, competitive prediction when both genes of a pair are unseen, and recovery of HSP90AA1 consequences and candidate CML targets.
- **What is new:** The graph is used to guide a distributional transport model rather than merely encode a perturbation or impose a fixed message-passing decoder.
- **What is bad:** The main evidence is benchmark and CML/cell-line based; there is no donor-disjoint neural, spatial, or disease-context transport test. “Unseen” targets may still be close to training targets in the knowledge graph, so performance must be stratified by graph distance and compared with permuted, degree-matched, and expression-derived graphs. OT couplings remain inferred, not observed cell-level counterfactuals.
- **Why it matters for AIVC:** It is a direct graph-plus-flow competitor to SPEAR and to the proposed graph transformer, and may expose whether explicit attention is needed at all once perturbation priors and distributional transport are modeled well.
- **Future research idea:** Run GFM, SPEAR, GAT, graph transformer, and pure transformer under identical donor × target-family × cell-state holdouts; report delta metrics and uncertainty as a function of training-support and graph distance, with graph permutation and degree-preserving rewiring controls.

## 3. sctRNA-seq — READ NOW

**Citation:** Kida LC, Helmsauer K, Nalbant BN, Varela AA, Blattman SB, Chen Y-T, et al. *Single-cell transfer RNA sequencing reveals principles of translational regulation.* bioRxiv 2026.11.11.765974, posted 2026-11-13. https://doi.org/10.64898/2026.11.11.765974

- **Research problem:** A transcriptome-only virtual cell cannot explain why mRNA abundance and protein output diverge, because the tRNA layer that constrains translation is largely unmeasured at single-cell scale.
- **Method:** sctRNA-seq co-quantifies transcriptome-wide mRNA and tRNA; the authors profiled 364,841 cells, performed perturbation screens of protein-coding genes and tRNA loci, and extended the assay to mRNA–tRNA–protein profiling in primary human T cells.
- **Key result:** The study identifies metabolic and Pol III-linked tRNA modules, coupling between codon demand and anticodon composition during hematopoietic differentiation, tRNA contributions to mRNA–protein discordance—especially for transcription factors and selenoproteins—and a promoter-defined stress-responsive tRNA module.
- **What is new:** It makes translational capacity an experimentally measurable, perturbable single-cell state rather than an omitted latent variable inferred from RNA alone.
- **What is bad:** This is an assay/resource paper, not a virtual-cell predictor. tRNA abundance does not measure charging, modification, ribosome occupancy, or translation rate; the demonstrated systems are hematopoietic/T-cell rather than neural, and adding the modality may be experimentally expensive and sparse.
- **Why it matters for AIVC:** It identifies a missing causal layer that could explain apparent perturbation-model errors and RNA–protein mismatch; this matters for mechanistic claims and multimodal K99 aims more than for the first RNA-only architecture benchmark.
- **Future research idea:** In a small neural perturbation panel, jointly measure mRNA, tRNA, and protein and test whether a tRNA-conditioned decoder improves held-out protein-response prediction beyond RNA-only, codon-usage-only, and cell-state baselines.

## 4. Chimera — SAVE

**Citation:** Inecik K, Sevinc Sevinc ES, Erken E, Theis F. *Chimera: Cross-Species Single-Cell Generative Modeling of Expression Deployment Relative to Protein Conservation.* bioRxiv 2026.11.11.766029, posted 2026-11-13. https://doi.org/10.64898/2026.11.11.766029

- **Research problem:** Protein sequence conservation is an incomplete guide to whether another species deploys a gene in the same cell types and expression pattern as humans—an important premise for disease models and target validation.
- **Method:** A cross-species generative model aligns single-cell atlases and, for each one-to-one ortholog, estimates count evidence for shared deployment plus Δɑ, the deployment evidence above or below that expected from protein identity.
- **Key result:** Protein identity tracked dN/dS while Δɑ did not; specialized-cell genes exceeded sequence-based expectations in 23 of 24 cohorts, approved drug targets did so more often than matched genes, and held-out-species examples showed both conserved deployment with weak sequence conservation and level shifts despite conserved proteins.
- **What is new:** It separates two axes usually collapsed into “conservation”: molecular sequence and cell-type-specific expression deployment.
- **What is bad:** The one-to-one-ortholog restriction excludes duplicated and lineage-specific genes, atlas composition and annotation can masquerade as deployment differences, and shared steady-state deployment does not establish conserved perturbation response or mechanism.
- **Why it matters for AIVC:** It provides a principled filter for deciding which SCZ genes and pathways can be transferred from mouse or organoid evidence into a human DLPFC virtual cell and where the model should abstain.
- **Future research idea:** Define a perturbational Δɑ by adding matched human–mouse CRISPR or stimulation atlases, then test whether deployment residuals predict cross-species response transfer better than sequence identity, baseline expression, or pathway membership.

## 5. SpOTr — SAVE

**Citation:** Ferreira PF, Kviman O, Lagergren J. *Phylospatial optimal transport for single-cell and spatial transcriptomics data integration.* bioRxiv 2026.11.11.765961, posted 2026-11-13. https://doi.org/10.64898/2026.11.11.765961

- **Research problem:** Spot-based spatial transcriptomics cannot resolve closely related tumor clones, while dissociated single-cell data can recover lineage but lose location.
- **Method:** SpOTr alternates a cell2location-style negative-binomial deconvolution model with entropic Fused Gromov–Wasserstein optimal transport, matching cell–cell distances in a phylogenetic tree to spot–spot spatial distances while accounting for expression and microenvironment composition.
- **Key result:** It recovered clone locations better than expression-only methods in simulation and PEtracer lineage-traced tumors and mapped copy-number clones in a human colorectal liver metastasis. The full paper also shows the advantage shrinks when related clones are spatially dispersed.
- **What is new:** It treats lineage geometry as a structural prior for spatial mapping rather than asking expression alone to distinguish near-identical clones.
- **What is bad:** Its key assumption—phylogenetic proximity implies spatial proximity—is violated by migration and mixing, exactly where the reported performance declines. It is specialized to matched tumor lineage/spatial data and does not predict interventions or establish a general tissue dynamics model.
- **Why it matters for AIVC:** The reusable idea is multi-geometry alignment: biological relationships should constrain spatial placement only when their empirical concordance is validated, not as an unconditional graph prior.
- **Future research idea:** In cortical organoids with lineage barcodes and spatial profiling, compare lineage-aware and lineage-blind AIVC models under clone-dispersal stress tests; learn a gate that downweights lineage edges when observed spatial mixing contradicts them.
