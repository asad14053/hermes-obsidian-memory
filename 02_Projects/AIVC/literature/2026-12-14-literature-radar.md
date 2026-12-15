---
tags: [AIVC, literature-radar, perturbation-prediction, spatial-multiomics, signaling, schizophrenia]
date: 2026-12-14
previous_radar: 2026-12-11
---

# AIVC Literature Radar — 2026-12-14

Coverage: newly indexed arXiv/bioRxiv work after the 2026-12-11 radar, deduplicated against the previous radar session/note. Selection emphasizes perturbation generalization, disease-context transfer, regulatory priors, spatial multi-omics, and direct psychiatric relevance. No new paper directly validates an AIVC in schizophrenia. All five are preprints except where noted; all quantitative claims below are author-reported.

## 1. CAR-CellGemma — READ NOW

**Citation:** Ling R, Zhang C, Zhou G, Xiong G, Li K, Chen D, Chen M, Zhou R. *Single-cell perturbation and outcome prediction in CAR-T therapy with CAR-CellGemma.* bioRxiv 2026.12.09.772501v1 (posted 2026-12-11). https://doi.org/10.64898/2026.12.09.772501

- **Research problem:** Generalize perturbation predictions from heterogeneous single-cell studies to unseen genetic edits, clinical centers, CAR constructs, and patient outcomes.
- **Method:** Harmonizes 49 human scRNA-seq cohorts (5,553,113 cells; 546 patients/donors; 19,662 paired transitions; 20,273 genes) and adapts CellGemma-E4B with LoRA plus bounded FiLM to predict whole-transcriptome residuals in one forward pass.
- **Key result:** Reports superiority to linear, graph, and single-cell foundation baselines on held-out genetic perturbations and transfer across six external centers. In a blind lymphoma infusion product, 36 in-silico edits/constructs recovered known stemness enhancers while 8/8 negative controls remained negative (P=0.0063). Without outcome-label training, baseline predictions reached AUROC 0.638 for response and 0.640 for complete response across 446 patients; early post-infusion updating reached disease-stratified C-index 0.747 and Harrell C 0.778.
- **What is new:** Couples perturbation residual prediction, external-center transfer, in-silico intervention ranking, and clinical outcome stratification in one disease-specific model.
- **What is bad:** Multiple datasets and task definitions create substantial harmonization and leakage risk; the abstract does not establish donor-, study-, perturbation-, and outcome-label separation for every comparison. AUROCs near 0.64 are modest, and retrospective association is not prospective intervention validation. The language-backbone ablation does not show that a large foundation model beats a carefully matched small retrieval/linear model under equal information.
- **Why it matters for AIVC:** It is a template for a disease-specific AIVC but raises the exact bar the SCZ project must clear: sealed donor/site/perturbation splits, simple baselines, and clinically meaningful external endpoints.
- **Future idea:** Build an SCZ-Cell model using multi-cohort DLPFC data, but pre-register a four-axis holdout (donor, cohort, perturbation, diagnosis) and test whether predicted edits recover independent electrophysiology or morphology rather than diagnosis labels alone.

## 2. LeukoFlux — READ NOW

**Citation:** Bayindir Y. *LeukoFlux: Zero-Shot Perturbation Modeling for Drug Sensitivity and CAR-T Priming in AML.* bioRxiv 2026.12.09.772087v2 (2026). https://doi.org/10.64898/2026.12.09.772087

- **Research problem:** Test whether a perturbation foundation model trained around cell-line screens can transfer zero-shot to primary-patient transcriptomes and nominate drug-based immunotherapy priming strategies.
- **Method:** Uses CellGemma-E4B with a log(1+CP10K)-calibrated continuous decoder; benchmarks K562 and cross-lineage H1 perturbations, projects predictions into 707 BeatAML profiles, and screens 233 compounds across five myeloid/genotype contexts (1,165 simulations), penalizing housekeeping disruption and acute cytotoxicity.
- **Key result:** Predicted signature reversal correlated with ex-vivo sensitivity for venetoclax (r=-0.49; -0.72 in NPM1-mutant samples) and sorafenib (r=-0.37; pooled standardized r=-0.42), while the inactive palbociclib control was null (r=0.03). The screen prioritized BTK inhibitors, belinostat, and genotype-selective antigen inducers; reported pathways survived FDR<0.05.
- **What is new:** Connects zero-shot transcriptomic perturbation prediction to patient-level pharmacology, a negative-control drug, genotype contexts, and an explicit therapeutic design objective.
- **What is bad:** Single-author preprint, retrospective correlations, small drug-specific effective sample sizes, and no prospective validation of nominated priming compounds. Transfer from K562/H1 to primary AML is asserted through downstream association rather than direct measured paired responses; rucaparib's reported IL3RA log2FC of +0.022 is biologically tiny. Foundation-model value versus simple signature matching/retrieval is unresolved.
- **Why it matters for AIVC:** It shows a plausible disease-translation path but also how easily an AIVC can overclaim from cell-line perturbations to patients. Negative controls, genotype strata, and independent functional endpoints should be mandatory.
- **Future idea:** For SCZ, predict reversal of donor-specific disease programs, but validate against measured neuronal physiology and include inactive compounds plus direction-shuffled signatures to quantify how much ranking comes from generic anti-disease similarity.

## 3. AlphaFold Kinome — READ NOW

**Citation:** Basu S, Zielinski M, Assael Y, et al. *Structure-based prediction of kinase signalling across evolution.* bioRxiv 2026.12.10.772706v1 (posted 2026-12-11). https://doi.org/10.64898/2026.12.10.772706

- **Research problem:** Infer kinase–substrate–phosphosite relationships when motif screens are incomplete, positional-independence assumptions fail, and many kinases lack experimental profiling.
- **Method:** AlphaFold Kinome adapts an AlphaFold 3 architecture to score kinase–substrate interactions from 3D structural representations, including active-site complementarity and distal selectivity; outputs calibrated interaction probabilities and site-level trust scores and supports zero-shot cross-species transfer.
- **Key result:** Reports better recovery of serine/threonine interactions than peptide-specificity screens and sequence deep models; zero-shot transfer recovered canonical fission-yeast pathways and identified previously unannotated mitotic substrates validated in vivo. Kinome-wide predictions for human and five model organisms were released.
- **What is new:** Adds structural, calibrated, site-specific signaling evidence that can cover poorly profiled kinases rather than relying only on literature or sequence motifs.
- **What is bad:** Predicted physical compatibility is not equivalent to a context-active edge; compartment, abundance, phosphatases, scaffolds, and stimulus timing can dominate in cells. The abstract does not provide effect sizes for all headline comparisons, and using predicted edges as fixed GRN truth could inject confident but biologically inactive structure.
- **Why it matters for AIVC:** AFK could supply weighted, uncertainty-aware signaling priors upstream of a perturbation graph, but only as optional evidence—not a hard adjacency matrix.
- **Future idea:** Add AFK edges to an SCZ neuron signaling graph with trust scores, then learn context gates from measured phosphoproteomics/transcriptomics and test whether the prior improves double-OOD perturbation residuals beyond PPI, motif, retrieval, and no-graph baselines.

## 4. Spatial multi-omics benchmark — READ NOW

**Citation:** Xiao G, Wang C, Liu Y, et al. *Benchmarking computational methods for spatial multi-omics integration.* bioRxiv 2026.12.10.772854v1 (posted 2026-12-11). https://doi.org/10.64898/2026.12.10.772854

- **Research problem:** Determine whether integrating spatial modalities actually improves representations and which methods are robust, scalable, and usable.
- **Method:** Benchmarks 15 integration methods across 39 slices from 23 datasets on integration quality, incremental gain over single modalities, robustness, scalability, and usability; introduces a lightweight Spatial-OEC strategy for very large slices.
- **Key result:** Multi-omic integration beat the best single-modality counterpart in only 14% of evaluable comparisons. Spatial-OEC scaled to a slice with more than 650,000 cells.
- **What is new:** Evaluates *integration gain* rather than merely whether modalities can be fused, directly testing whether extra modalities add information beyond the strongest single-omic baseline.
- **What is bad:** Benchmark rankings can be driven by preprocessing, selected metrics, dataset/task composition, and imperfect biological labels. Integration quality is not perturbation prediction, donor generalization, causal identification, or disease-mechanism recovery; Spatial-OEC's biological fidelity needs task-specific validation.
- **Why it matters for AIVC:** A multimodal AIVC cannot justify complexity by showing a coherent latent space. Each modality must add held-out predictive value beyond RNA-only, spatial-only, and strongest-single-modality baselines.
- **Future idea:** Run a modality-value ladder in DLPFC—RNA; RNA+spatial neighbors; +chromatin; +morphology—under donor-held-out and cortical-block holdouts, measuring perturbation residuals, calibration, and SCZ disease-effect preservation at each step.

## 5. Adversity-linked psychiatric multi-omics — READ NOW

**Citation:** Ahsan T, Kaul D, Curry AR, et al. *Adversity-linked cell-type-specific molecular changes in the orbitofrontal cortex in major psychiatric disorders.* bioRxiv 2026.12.11.773433v1 (2026). https://doi.org/10.64898/2026.12.11.773433

- **Research problem:** Identify cell-type and regulatory mechanisms linking adversity exposure to schizophrenia, major depression, and bipolar disorder rather than treating diagnosis as the only disease context.
- **Method:** Profiles orbitofrontal cortex BA11 from 91 donors (34 controls; 57 psychiatric) stratified by adversity, combining about 800,000 single-nucleus transcriptomes, 400,000 single-nucleus chromatin profiles, and spatial transcriptomics.
- **Key result:** Deep-layer excitatory neurons and oligodendrocyte progenitor cells were most affected. Deep-layer neurons showed increased dendritic-morphogenesis signals and SH3GL2, disrupted FOSL2/STAT1 networks converging on spine remodeling, and repressed DNA repair; OPC proliferation/differentiation and astrocyte signaling were altered. Spatial data suggested fewer deep-layer excitatory neurons and more OPCs with adversity.
- **What is new:** Treats adversity as a cross-diagnostic biological context and triangulates expression, chromatin, inferred regulation, and spatial abundance in human psychiatric cortex.
- **What is bad:** This is observational postmortem evidence in BA11, not DLPFC perturbation data. Pooling diagnoses may reveal shared adversity biology but obscure SCZ-specific effects; exposure ascertainment, medication, agonal state, cell abundance, and expression-state changes can confound associations. Inferred FOSL2/STAT1 and astrocyte-signaling edges are hypotheses, not causal mechanisms.
- **Why it matters for AIVC:** The user's SCZ AIVC may need an exposure/stress context axis, and its donor-state representation should separate diagnosis, adversity, cell abundance, and molecular state rather than collapsing them into one disease token.
- **Future idea:** Test FOSL2/STAT1 and astrocyte-to-deep-layer-neuron signaling perturbations in donor-derived cortical models stratified by SCZ and adversity proxies, then ask whether the AIVC predicts molecular and electrophysiological responses across both axes.

## Program implication

The strongest combined message is not “use a larger transformer.” It is: build disease-specific transfer around sealed multi-axis holdouts; make every multimodal branch prove incremental value; use structural signaling resources as uncertainty-weighted priors rather than truth; evaluate patient relevance with negative controls and independent function; and model adversity/exposure separately from diagnosis. For the current AIVC, the immediate design addition is a pre-registered donor × cohort × perturbation × diagnosis evaluation matrix plus a modality-value ladder and an explicit abstention/calibration policy.
