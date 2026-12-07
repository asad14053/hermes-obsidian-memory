---
tags: [AIVC, literature-radar, single-cell-foundation-model, multimodal-single-cell, spatial-transcriptomics, model-audit, regulatory-network, pathology-foundation-model]
date: 2026-11-27
previous_radar: 2026-11-25
---

# AIVC Literature Radar — 2026-11-27

Coverage: arXiv submissions and bioRxiv postings newly discoverable after the [[2026-11-25-literature-radar]] cutoff, screened through 2026-11-27 10:05 UTC. Exact-title comparison against the prior radar note and searchable radar session history found no prior report of these five papers. No new schizophrenia-specific paper met the methodological bar. All five are unreviewed preprints; results below are author-reported.

## 1. Count/value audit of single-cell foundation models — READ NOW

**Citation:** Zhang L, Yang Y, Li SZ. *Do single-cell foundation models need 512 dimensions for one number?* bioRxiv 2026.11.24.768376, posted 2026-11-26. https://doi.org/10.64898/2026.11.24.768376

- **Research problem:** Determine what high-dimensional count/value embeddings in single-cell transformers actually compute, and whether apparent biological structure is instead driven by library depth, rank, gene frequency, or graph degree.
- **Method:** A controlled transformer separates a narrow count-value track from a wide gene-identity backbone; value curves are linearized or clamped, rank and standardized magnitude are grafted onto scGPT, and attribution/attention/dictionary/probe readouts are tested against matched nuisance controls.
- **Key result:** A four-dimensional value track retained nearly all masked-prediction net gain; a straight line replaced pretrained value curves with little transfer loss. Clamping detected-gene values retained most gains in annotation, surface-protein prediction, and perturbation-shift consistency. Gene offsets plus three linear cell-level scalars approximated masked prediction and predicted sensitivity to count thinning.
- **What is new:** This is a mechanistic compression/audit of count encoding, not another downstream benchmark. It separates gene identity from count value and asks what extra dimensions earn.
- **What is bad:** The evidence is tied mainly to masked prediction, annotation, protein prediction, and a perturbation-shift consistency proxy; it does not show that a four-dimensional value path is sufficient for donor-held-out response magnitude, combinations, rare states, or spatial propagation. “Retains most gain” is not equivalent to causal fidelity.
- **Why it matters for AIVC:** A large Biology + Perturbation Graph Transformer can appear sophisticated while using depth, detection, and gene identity as shortcuts. Value encoding and every interpretation layer need nuisance-matched controls before graph attention is called biological.
- **Future research idea:** Build matched AIVC encoders with 2-, 4-, 32-, and 512-dimensional value tracks while keeping the gene/perturbation backbone fixed; evaluate donor-held-out perturbation deltas after library-size equalization, count thinning, rank preservation, and within-donor depth swaps.

## 2. scOnion — READ NOW

**Citation:** Fu Z, Zhu J, Pease NA, Singh H, Das J, Lin X, Ma R. *scOnion: Cross-Modal Concordance-Aware Joint Analysis of Cells and Features in Single-Cell Multiomic Data.* bioRxiv 2026.11.24.769043, posted 2026-11-25. https://doi.org/10.64898/2026.11.24.769043

- **Research problem:** Standard multiomic integration emphasizes shared RNA/ATAC structure and can average away biologically meaningful cell-specific disagreement between modalities.
- **Method:** Spectral integration yields paired low-rank representations; scOnion computes per-cell cross-modal concordance, uses it to form a joint cell embedding that preserves strong structure from either modality, and induces a feature embedding to score regulatory-element-to-gene links.
- **Key result:** Across immune, neural, and developmental datasets, concordance patterns were reproducible and low-concordance cells were enriched for modality-specific structure. Candidate distal regulatory-element-to-gene links had stronger external support from Hi-C contacts and fine-mapped eQTLs than baseline linkage methods. Roughly 70,000 cells plus links were processed on CPU in about 30 minutes.
- **What is new:** It treats RNA–chromatin disagreement as a signal and propagates it into both cell-state and feature-level regulatory analyses instead of forcing modality agreement.
- **What is bad:** Concordance remains observational and can reflect assay noise, sparsity, or preprocessing as well as biology. Hi-C/eQTL enrichment does not establish cell-state-specific edge direction, and no intervention benchmark shows that the inferred links improve perturbation prediction.
- **Why it matters for AIVC:** A multimodal AIVC should not simply average RNA and ATAC. Cell-specific discordance can serve as a state variable or reliability gate on regulatory edges, especially in disease and differentiation.
- **Future research idea:** Compute donor- and cell-state-specific RNA–ATAC concordance in SCZ neural cells, use it to gate graph edges or experts, and test whether this improves held-out CRISPR responses over shared-latent integration, RNA-only, ATAC-only, and randomly gated controls.

## 3. SCATTER — READ NOW

**Citation:** Huang L, Gong Y, Lin W, Jiang L, Shen H, Zhang C, Deng H-W. *Resolving cell states in spatial transcriptomics with SCATTER.* arXiv:2611.34798v1, submitted 2026-11-25. https://arxiv.org/abs/2611.34798v1

- **Research problem:** Spot-level expression mixes cell composition with within-cell-type state changes, so apparent spatial programs may be compositional rather than cellular responses.
- **Method:** SCATTER uses local spatial context to weight single-cell reference profiles, jointly fits cell-type proportions and local relative expression, regularizes proportions with Cell2location estimates, and allocates observed counts with learned gene-specific calibration factors.
- **Key result:** In five imaging-derived pseudo-spot benchmarks, SCATTER had higher cross-spot correlation for 82.8–99.8% of evaluated gene–cell-type pairs versus DestVI, PANDA, and STged in pairwise comparisons. Applications recovered tumor-neighborhood programs, lesion-associated glial states in multiple-sclerosis brain, and invasive-front cell-state programs.
- **What is new:** It explicitly targets within-cell-type spatial expression while jointly handling composition, rather than treating deconvolution and cell-state recovery as separate steps.
- **What is bad:** Performance depends on the reference and Cell2location initialization; pseudo-spots from imaging data are not a substitute for ground-truth whole-transcriptome cell profiles in real spots. Downstream ligand–receptor and regulon findings remain observational, and no perturbation tests whether reconstructed states predict interventions.
- **Why it matters for AIVC:** DLPFC spot-level training targets can confound layer/cell composition with true disease or perturbation response. The AIVC should train or validate on cell-type-resolved spatial states, not raw spot changes alone.
- **Future research idea:** Infer donor-specific neuronal, astrocytic, microglial, and oligodendroglial programs across SCZ DLPFC layers with SCATTER, then test whether these reconstructed states improve response prediction in held-out spatial perturbation or co-culture data versus raw spots and pseudobulk deconvolution.

## 4. BioScore — SAVE

**Citation:** Vilars P, Trinh VQ-H, Vakalopoulou M, Samaras D, Christodoulidis S, Hosseini MS. *A gene informed benchmark for BioScoring of pathology foundation models.* arXiv:2611.34930v1, submitted 2026-11-25. https://arxiv.org/abs/2611.34930v1

- **Research problem:** Downstream classification scores do not reveal which cellular biology a pathology foundation model actually represents.
- **Method:** A sparse autoencoder decomposes patch embeddings; features are grouped, and each group is scored by how specifically it tracks one of 52 marker-defined cell identities measured by matched Xenium spatial transcriptomics across 27 sections from 13 organs.
- **Key result:** Eight pathology encoders all exceeded three natural-image encoders (BioScore 0.299–0.371 versus 0.214–0.232), with paired tests separating three pathology-model tiers. The model ranking agreed with a supervised probe (Kendall τ=0.82), while per-identity results exposed weak representations for some rare immune identities.
- **What is new:** It asks whether an unsupervised feature is spatially aligned with measured cell identity, not merely whether a supervised head can decode labels.
- **What is bad:** Marker-derived identity maps and sparse-autoencoder grouping introduce their own assumptions; a feature following an identity is neither a mechanism nor a causal response. The benchmark focuses on pathology images and cell identity, not perturbation, brain transfer, or longitudinal state dynamics.
- **Why it matters for AIVC:** The same principle can audit whether a multimodal AIVC actually represents SCZ-relevant cell/niche programs rather than only performing well on aggregate endpoints.
- **Future research idea:** Build an AIVC “PerturbScore”: use matched spatial RNA/protein or imaging after intervention to test whether internal features specifically track measured cell-state and niche-response programs, including rare-state preservation, without training a probe on those labels.

## 5. Spatial process–process networks — SAVE

**Citation:** Hansen J, Iyengar R. *Functional cooperation, adaptation and synchronization of subcellular processes in cellular neighborhoods as inferred from spatial transcriptomics.* bioRxiv 2026.11.24.768887, posted 2026-11-25. https://doi.org/10.64898/2026.11.24.768887

- **Research problem:** Spatial analyses focus on cell-type composition and ligand–receptor pairs, leaving coordination between downstream cellular processes in neighboring regions largely unmodeled.
- **Method:** The authors construct networks of functionally interacting subcellular processes that exclude shared genes and parent–child pathway relationships, then combine these with spatial process activities. Process-label and spot-location shuffles distinguish functional-network structure from local spatial enrichment.
- **Key result:** In human kidney spatial datasets, the framework identified putative cooperation (basement-membrane assembly with cell–matrix adhesion), adaptation (complement synthesis with inhibition), and synchronization (folate/cobalamin metabolism; pre-mRNA splicing/nuclear export) between neighboring spots.
- **What is new:** It elevates the graph from ligand/receptor or gene pairs to interactions between effector processes and uses two distinct nulls to separate functional relatedness from local coordination.
- **What is bad:** The findings are observational, kidney-specific, and based on predefined process annotations; spatial co-activity does not establish communication, direction, or perturbation response. Spot mixtures and shared latent tissue gradients can survive both simple shuffles.
- **Why it matters for AIVC:** A process-level graph may be more stable and interpretable than a genome-scale gene graph, but it should be treated as a hypothesis layer rather than causal wiring.
- **Future research idea:** Compare gene-, pathway-, and process-level graph transformers in DLPFC; require process edges to replicate across donors and improve held-out perturbation deltas beyond distance-matched, degree-matched, and spatial-gradient-preserving null graphs.

## Program implication

The new evidence argues for a more disciplined AIVC stack: (1) compress and nuisance-audit count/value encoding before scaling transformers; (2) preserve RNA–ATAC disagreement instead of forcing one shared latent; (3) separate spatial composition from within-cell-type state; (4) audit what internal features biologically represent; and (5) test process-level graphs as a simpler alternative to dense gene graphs. The near-term differentiator should be strict donor × target × state holdouts with depth/count controls and experimentally measured response—not model size or graph attention alone.
