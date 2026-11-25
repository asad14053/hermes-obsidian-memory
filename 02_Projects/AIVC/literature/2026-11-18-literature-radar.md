---
tags: [AIVC, literature-radar, multicellular-transformer, perturbation-prediction, sequence-model, spatial-causal-discovery, schizophrenia, mitophagy]
date: 2026-11-18
previous_cutoff: 2026-11-16T10:01:21Z
screened_through: 2026-11-18T10:01:15Z
---

# AIVC Literature Radar — 2026-11-18

Compared against [[2026-11-16-literature-radar]] (Perturb-Tags, Graph-guided Flow Matching, sctRNA-seq, Chimera, SpOTr) and searchable prior AIVC radar history. None of the five below was previously reported. MCT, the spatial-causal study, and the 22q11.2 schizophrenia study appeared in the November 16 bioRxiv posting cycle after the prior run; the conditioning audit was posted November 17; OCCAM was submitted to arXiv after the prior cutoff. All are unreviewed preprints and results are author-reported.

## 1. Multicellular Transformer (MCT) — READ NOW

**Citation:** Wiatrak M, Andersson A, Hoi KH, Biancalani T, BenTaieb A. *Learning gene co-regulation across cells with Multicellular Transformer.* bioRxiv 2026.11.14.766251, posted 2026-11-16. https://doi.org/10.64898/2026.11.14.766251

- **Research problem:** Most single-cell foundation models treat cells independently and therefore cannot directly learn gene regulation that depends on the cellular population or tissue environment.
- **Method:** MCT takes a set of cells from the same biological sample as its modeling unit and learns context-aware gene embeddings jointly across cells. It was trained on more than 4,200 samples spanning over 30 tissues.
- **Key result:** The authors report recovery of ligand–receptor relationships, cross-cell signaling programs, and spatial co-localization patterns from scRNA-seq; contextual embeddings reveal disease-specific gene-neighborhood rewiring in SLE and COVID-19 and predict population-level cancer perturbation effects without task-specific training.
- **What is new:** It moves the foundation-model context window from one cell to a multicellular sample, creating a practical tissue-context representation without requiring every training sample to have spatial coordinates.
- **What is bad:** Cells from the same dissociated sample are not necessarily physical neighbors. Sample composition, cell abundance, donor, tissue processing, and disease labels can masquerade as cross-cell regulation or spatial proximity. The reported perturbation task is population-level and zero-shot, not a demonstrated cell-resolved counterfactual or causal propagation model; the abstract provides no donor-disjoint neural or schizophrenia test.
- **Why it matters for AIVC:** This is a strong architecture alternative to a cell graph: cross-cell attention may capture useful sample context without committing to possibly wrong graph edges. It also exposes the key question for the Biology + Perturbation Graph Transformer—does explicit adjacency add value beyond set-level context?
- **Future research idea:** Train matched DLPFC models using (i) independent cells, (ii) donor/sample sets, (iii) cortical-layer sets, and (iv) true spatial neighborhoods. Compare perturbation deltas under donor holdout while shuffling cells within donors, across donors, and across layers to separate composition from local interaction.

## 2. OCCAM — READ NOW

**Citation:** Bendidi I, Kenyon-Dean K, Denton AK, Genovesio A, Noutahi E. *OCCAM: Improved Single-Cell Representation Learning and Perturbation Effect Prediction.* arXiv:2611.21959v1, submitted 2026-11-16. https://arxiv.org/abs/2611.21959v1

- **Research problem:** Determine whether a comparatively simple model can generalize perturbation effects across cell contexts and compose single-gene responses into double perturbations better than transformer, flow, and diffusion systems.
- **Method:** A 90M-parameter MLP learns cell representations by swap-in denoising of 44,728-gene vectors. A frozen encoder is FiLM-conditioned on perturbation features from GO/STRING neighborhoods, GenePT text, and ESM2 protein sequence; a delta-direction loss supplements expression reconstruction. Double perturbations are predicted by applying two single-gene operators in both orders and averaging.
- **Key result:** OCCAM had the strongest aggregate representation score among the controlled models, improved cross-context few-shot prediction over four retrained competitors and direct transfer, best distinguished perturbations in cell lines held out from predictor training, and improved double-perturbation prediction over competing models and summed singles. The authors explicitly report that accurate expression-level prediction remains difficult.
- **What is new:** The paper combines a simple full-expression MLP, swap-in corruption, multimodal perturbation features, delta-aligned supervision, and order-averaged operator composition; there is no graph message passing despite the biological network input.
- **What is bad:** Experiments remain cell-line based. The main few-shot setting observes the target perturbation in another line and the target line under other perturbations, so it is not simultaneous target-and-context extrapolation. Double-perturbation validation data select checkpoints, and the representation pretraining split can share studies and cell types. Strong results may therefore reflect good features and split design rather than a general cellular world model.
- **Why it matters for AIVC:** OCCAM is a mandatory simplicity control. If a graph transformer does not beat it under strict donor × target-family × cell-state holdouts, the architectural novelty is not earning its complexity.
- **Future research idea:** Build an OCCAM arm with identical SCZ gene, protein, text, and graph features; compare it with pure transformer, GAT, and graph transformer while holding out donors and target families jointly and reporting delta direction, amplitude, support distance, and uncertainty.

## 3. Cell-state conditioning audit — READ NOW

**Citation:** He H, Sun J, Xu J, Abudureyimu M, Yang Y, Huang Y, Wang Z, Xia Q, Wang S. *Cell-state conditioning predicts the expression response to an unseen stimulus but not stimulus-dependent genetic effects.* bioRxiv 2026.11.16.767041, posted 2026-11-17. https://doi.org/10.64898/2026.11.16.767041

- **Research problem:** Test whether a sequence-to-expression model conditioned on a user-supplied single-cell state can carry an experimental perturbation and identify genetic effects specific to that state.
- **Method:** The authors condition a second-generation sequence model on disjoint interferon-β-stimulated and unstimulated CD14+ monocytes, compare predicted and measured expression contrasts, run a 15-condition calibration and target-gene deletion test, and evaluate stimulation-specific eQTL effects with preregistered analyses and visibility controls.
- **Key result:** Predicted versus measured response reached Spearman ρ=0.616 across 119 genes (95% CI 0.486–0.716) and 0.607 after deleting all target genes from the conditioning input. Across 15 conditions, predicted overlap tracked measured biological overlap (slope 0.73; Pearson 0.92). The apparent condition-specific eQTL signal vanished when both states had to show a measurable predicted effect (p=0.0019 to 0.443). Neither model catalogue contained an experimentally perturbed sample.
- **What is new:** This separates two claims usually conflated in foundation models: conditioning can reproduce an average stimulated state while failing to identify stimulus-dependent variant effects. It also exposes ratio-gating and credible-set-label artifacts in the evaluation itself.
- **What is bad:** The positive result covers one stimulus, one cell type, one dataset, and 119 genes; the variant analysis is limited by noisy fine-mapping labels and modest arm sizes. It does not establish genetic-perturbation prediction, neural transfer, or cell-resolved counterfactual fidelity.
- **Why it matters for AIVC:** A cell-state embedding can look biologically responsive while lacking the interaction terms needed for genotype × state or perturbation × context prediction. AIVC claims should therefore distinguish mean state transfer from conditional causal effects.
- **Future research idea:** Condition a sequence model on control and stimulated SCZ-relevant neuronal/glial states, then test variant × state effects against paired CRISPR/MPRA measurements with direct allelic activity, visibility gates in both conditions, and donor-disjoint evaluation.

## 4. Reversible mitophagy defect in 22q11.2 schizophrenia — READ NOW

**Citation:** Stronati E, Rossano AJ, Li J, Stoesser AR, Wallace DC, Giulivi C, Anderson SA. *Variable penetrance of schizophrenia in 22q11.2 deletion syndrome is associated with impaired, but reversible, neuronal mitophagy.* bioRxiv 2026.11.13.766189, posted 2026-11-16. https://doi.org/10.64898/2026.11.13.766189

- **Research problem:** Explain why only a subset of people with the same high-risk 22q11.2 deletion develop schizophrenia and identify a reversible cellular mechanism.
- **Method:** The study compares donor-derived NGN2 excitatory neurons from controls, 22q11.2 deletion carriers with schizophrenia, and carriers without psychosis using transcriptomics, proteomics, mitochondrial age/potential and mitophagy imaging, lysosomal-pH assays, and acidifying nanoparticles.
- **Key result:** +Schizophrenia neurons contained older, more depolarized mitochondria, downregulated mitophagy-related pathways, and had elevated lysosomal pH. Restoring lysosomal acidity improved mitophagy and induced mitochondrial-biogenesis transcription factors, whereas unaffected deletion carriers showed stronger compensatory turnover/biogenesis.
- **What is new:** The disease contrast holds the major CNV constant and points to failed lysosome–mitophagy compensation as a penetrance/resilience mechanism, then demonstrates partial reversibility rather than only an association.
- **What is bad:** The model is a donor-derived NGN2 excitatory-neuron/rat-astrocyte culture, not an isogenic, multicellular cortical system; donor background, reprogramming, and differentiation can confound the penetrance contrast. It does not show that rescue normalizes synaptic/circuit phenotypes, generalizes to idiopathic polygenic schizophrenia, or survives in vivo pharmacology.
- **Why it matters for AIVC:** This supplies a concrete SCZ state variable and intervention axis—lysosomal acidity → mitophagy → mitochondrial biogenesis—that RNA-only DLPFC models may miss. It is suitable as a disease-focused validation case for multimodal, intervention-aware virtual cells.
- **Future research idea:** Generate longitudinal RNA/protein/metabolite/organelle-imaging data after lysosomal-acidification and mitophagy perturbations in isogenic 22q11.2 and polygenic-risk cortical co-cultures; test whether an AIVC predicts both molecular rescue and synaptic physiology in held-out donors.

## 5. Spatial causal discovery in Visium — SAVE

**Citation:** Kummerfeld E, Wang Y, Williams L, Peters ST, Schmidt EL, DuFresne-To M, et al. *Spatial causal discovery reveals novel mechanisms of cellular senescence in human liver.* bioRxiv 2026.11.13.766422, posted 2026-11-16. https://doi.org/10.64898/2026.11.13.766422

- **Research problem:** Infer locally upstream and downstream transcripts around senescence markers while respecting spatial autocorrelation and testing a causal-discovery assumption in real spatial-omics data.
- **Method:** The authors add spatial-lag variables to two causal-discovery procedures (BOSSsrsi and LGLsrsi), test a Spatial Causal Markov Property across 10 marker genes and 11 human liver sections, and synthesize repeatedly inferred upstream/downstream genes followed by pathway analysis.
- **Key result:** All 110 marker–sample tests satisfied the proposed spatial Markov property at two or three spot distances. BOSSsrsi returned 224 upstream and 659 downstream genes; LGLsrsi returned 38 and 53. Most were absent from standard senescence lists, and pathway analyses suggested a stress/immune → integrin/TGF-β → extracellular-matrix feedback loop.
- **What is new:** It makes the spatial separation assumption explicit and empirically testable before applying causal discovery, rather than treating spatial proximity as automatically causal.
- **What is bad:** Observational Visium does not remove hidden confounding or establish intervention effects. The two algorithms disagree sharply in graph density, only 11 liver samples were studied, and testing the spatial Markov property does not validate edge direction or causal sufficiency. No inferred edge was perturbationally validated.
- **Why it matters for AIVC:** These graphs may be useful candidate priors or falsifiable hypotheses, but they should not be treated as ground-truth adjacency for a graph transformer. The method is most useful as an edge-stability and spatial-range diagnostic.
- **Future research idea:** Infer SCZ/control DLPFC spatial graphs per donor and layer, retain only cross-donor stable edges, and test whether they improve held-out perturbation deltas beyond expression-only, degree-matched, and rewired graphs; validate top local edges with spatial perturbation data.

## Screened but not selected

- **ST-FateFlow** (arXiv:2611.22256v1, submitted 2026-11-17) jointly models gene and coordinate velocity with FGW unbalanced OT and an auxiliary differentiation potential. Relevant, but displaced because its unpaired-snapshot assumptions and use case substantially overlap the recently reported stMIND and other spatial flow/OT dynamics papers; no intervention or schizophrenia validation.
