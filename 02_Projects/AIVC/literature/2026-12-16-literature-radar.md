---
tags: [AIVC, literature-radar, virtual-cell, perturbation-prediction, graph-transformer, spatial-transcriptomics, Alzheimer]
date: 2026-12-16
previous_radar: 2026-12-14
---

# AIVC Literature Radar — 2026-12-16

Coverage: new arXiv/bioRxiv records posted after the 2026-12-14 radar, deduplicated against `2026-12-14-literature-radar.md`. Ranking reflects direct relevance to cross-context perturbation prediction, graph-based regulation, spatial multicellular modeling, and the current K99 need for an aging/AD premise with an independent functional endpoint. All are preprints and quantitative claims are author-reported.

## 1. Macro — READ NOW

**Citation:** Li Y, Liu Z, Wu G, Wang T, Tang Z, Su B, Wang L. *Macro, a virtual cell model for predicting perturbation responses across cellular contexts.* arXiv:2612.21315v1 (2026). https://arxiv.org/abs/2612.21315v1

- **Research problem:** Predict which gene-knockdown effects transfer to a recipient cellular context and which downstream responses change by context.
- **Method:** Combines same-perturbation responses measured in other cell lines with gene-level predictions conditioned on recipient basal expression, followed by explicit amplitude calibration. Evaluation spans seven screens, about 10.68 million cells, and six human cell lines.
- **Key result:** Macro ranked first among nine methods across four held-out cell lines for direction fidelity, significant-gene reach, and normalized MAE. However, 86.4% of 47,681 target–readout effects were above threshold in only one of Jurkat or K562. On a matched HepG2 comparison, calibration improved the composite score, while adding the learned prediction to the calibrated measured donor yielded no clear gain.
- **What is new:** It separates perturbation identification, named-gene direction, and amplitude—and directly ablates how much performance comes from measured retrieval versus learned prediction.
- **What is bad:** The strongest component is measured same-target transfer, not the learned virtual cell. Cell lines are not primary disease cells; sign reversals were extremely rare and apparently not recovered. Strong aggregate rankings can obscure failure on the exact context-specific effects a disease model must predict.
- **Why it matters for AIVC:** This is the sharpest new warning against claiming novelty from architecture alone. GeneBridge/AIVC must beat same-perturbation retrieval plus calibrated residual transfer under identical information and must score named-gene direction separately from profile similarity.
- **Future idea:** Add a calibrated cross-context retrieval arm as a mandatory baseline and train a graph-conditioned residual model only on the residual unexplained by retrieval; pre-register direction accuracy for disease-critical genes as a primary endpoint.

## 2. FusePert — READ NOW

**Citation:** Dong K, Zhang S. *FusePert predicts transcriptional responses by integrating gene descriptions, prior knowledge graphs and expression profiles.* bioRxiv 2026.12.13.773655v1 (posted 2026-12-14). https://doi.org/10.64898/2026.12.13.773655

- **Research problem:** Generalize perturbation-response prediction across targets, readout genes, gene pairs, and cellular contexts while retaining mechanistic interpretability.
- **Method:** Represents every gene as both perturbation target and expression readout; initializes representations from expression, language-model gene descriptions, and multiple prior graphs; then refines them with a provenance-preserving multi-graph transformer.
- **Key result:** Reports higher prediction accuracy and perturbation specificity than seven methods across 12 benchmarks, including held-out contexts and unseen gene pairs. Learned attention produces directed target-to-response and undirected functional networks.
- **What is new:** The closest current analogue to a Biology + Perturbation Graph Transformer: heterogeneous graph sources remain distinguishable rather than being collapsed into one adjacency matrix, and target/readout roles are unified.
- **What is bad:** The abstract gives no effect sizes, uncertainty, split details, or evidence that attention weights recover causal edges. Language descriptions and curated graphs may leak functional labels; network interpretation could be post-hoc. It is unclear whether gains survive retrieval and calibrated linear/MLP baselines.
- **Why it matters for AIVC:** It overlaps directly with the proposed architecture and therefore raises both the novelty bar and the baseline bar. AIVC differentiation must come from disease-context conditioning, spatial/multicellular structure, causal validation, or better OOD design—not merely adding priors to a graph transformer.
- **Future idea:** Build a provenance-gated graph transformer in which PPI, TF-target, ligand-receptor, sequence, and text edges have separate uncertainty gates; test each source by leave-one-prior-out and shuffled-prior controls under donor × perturbation × diagnosis holdouts.

## 3. HEISN — READ NOW

**Citation:** Li Y, Yu Z, Zhang X, Wang H. *Inferring spatially varying intercellular and intracellular signaling via hierarchical graph neural networks.* bioRxiv 2026.12.11.773346v1 (posted 2026-12-14). https://doi.org/10.64898/2026.12.11.773346

- **Research problem:** Infer how extracellular ligand–receptor signaling and intracellular GRNs jointly vary across tissue space.
- **Method:** A hierarchical GNN couples cell/spot-level communication graphs with cell-specific intracellular regulatory graphs and co-updates both levels during training.
- **Key result:** Reports better accuracy and robustness than comparators on simulations; applications to oral squamous carcinoma and Alzheimer’s disease reveal spatially heterogeneous signaling and regulatory programs.
- **What is new:** It makes intercellular and intracellular graphs dynamically dependent instead of estimating CCC and GRNs in separate pipelines.
- **What is bad:** Real-tissue evaluation is mainly plausibility, not intervention-grounded truth. Simulation advantage depends on whether the generator resembles the model. Expression-derived ligand-receptor and GRN layers can create circular support, and joint inference does not establish causal signaling direction.
- **Why it matters for AIVC:** This is a plausible spatial-AIVC module, but it should be treated as a hypothesis generator. For a brain AIVC, niche-to-GRN coupling needs measured perturbations or orthogonal protein/function validation.
- **Future idea:** Predict cell-type-specific response to ligand blockade in AD/SCZ spatial data, then validate edges against ex vivo perturbation or matched phosphoproteomics; compare the coupled model with independent CCC+GRN pipelines and degree-matched graph nulls.

## 4. External state programs — READ NOW

**Citation:** Wong CW, Alakwe DK, Bai Y, et al. *External state programs shape the structure and trajectory of metastatic melanoma.* bioRxiv 2026.12.09.772114v1 (posted 2026-12-15). https://doi.org/10.64898/2026.12.09.772114

- **Research problem:** Link multicellular signaling niches to recipient-cell state and function rather than stopping at spatial co-localization.
- **Method:** Uses Slide-tags single-nucleus spatial transcriptomics to infer spatially coordinated ligand programs; builds a response-signature dictionary by ligand perturbation; connects the cohort to 56 external resources in an AI-agent discovery environment; performs targeted experimental validation.
- **Key result:** Identifies six recurrent hubs and 19 external state programs. POSTN+ fibroblasts and SPP1+ macrophages localize near neural-crest-like melanoma cells; experiments support POSTN-driven de-differentiation and SPP1 protection from IFNγ/TNFα growth inhibition.
- **What is new:** It closes a useful loop from spatial niche → perturbation response dictionary → cross-dataset evidence → functional experiment.
- **What is bad:** Cancer-specific programs may not transfer to brain tissue. Program inference and resource aggregation can amplify correlated evidence, only a small subset of relationships is experimentally tested, and an agentic environment does not itself add causal validity.
- **Why it matters for AIVC:** This is a stronger translational blueprint than a latent-space benchmark. A disease AIVC should produce a small, auditable set of niche-conditioned interventions and verify them functionally.
- **Future idea:** Construct DLPFC external-state programs from astrocyte, microglial, oligodendroglial, and neuronal ligands; build a perturbation dictionary in donor-derived neural cultures and prospectively test whether niche-conditioned predictions outperform cell-intrinsic models.

## 5. Spatial multimodal patch-seq in early amyloidosis — SAVE

**Citation:** Morello-Megias A, Dhulipalla BS, Shin J, et al. *Spatially-resolved multimodal profiling of entorhinal cortex layer IIa neurons in health and early amyloidosis.* bioRxiv 2026.12.11.772890v1 (posted 2026-12-15). https://doi.org/10.64898/2026.12.11.772890

- **Research problem:** Determine how spatial position, transcription, morphology, synaptic input, and electrophysiology jointly define early Aβ responses in selectively vulnerable entorhinal neurons.
- **Method:** Spatially resolved patch-seq combines whole-cell electrophysiology, morphology, and RNA sequencing in EC layer IIa neurons from wild-type and amyloid knock-in mice across lateral and medial entorhinal cortex.
- **Key result:** Aβ increased excitability through region-specific mechanisms—lower rheobase in MEC versus lower spike threshold, higher firing, and altered inputs in LEC—with stronger changes near the rhinal fissure. Aβ also suppressed metabolic genes and disrupted gene–function relationships including Igf1r–firing frequency and Cbln4–rheobase.
- **What is new:** Provides a measured molecular-to-functional response map with explicit spatial context in early amyloidosis, rather than diagnosis labels or transcriptomic endpoints alone.
- **What is bad:** Mouse, region-specific, cross-sectional evidence; gene–physiology associations are not causal, and broad transfer to human cortex or later AD is unproven. It is a validation dataset/template, not a virtual-cell method.
- **Why it matters for AIVC:** It directly addresses the current K99 reviewer gap: an aging/AD premise with a functional endpoint. It argues that location must be a conditioning variable and that held-out electrophysiology is a more credible endpoint than expression reconstruction alone.
- **Future idea:** Use the dataset for a preregistered proof-of-concept: train on molecular/spatial features while holding out electrophysiology, predict Aβ-induced excitability changes by region, and test whether graph/spatial conditioning adds value over basal expression and anatomical position alone.

## Program implication

The combined message is: start from calibrated measured-response retrieval; make graph provenance explicit; couple extracellular and intracellular models only with intervention-grounded evaluation; and judge a disease AIVC by a prospective functional endpoint. The immediate design change is a baseline ladder of retrieval → calibrated residual → graph-conditioned residual, scored separately for perturbation identity, named-gene direction, amplitude, and held-out function.
