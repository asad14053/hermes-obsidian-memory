---
tags: [AIVC, literature-radar, perturbation-prediction, virtual-cell, multimodal]
date: 2026-12-07
previous_radar: 2026-12-04
---

# AIVC Literature Radar — 2026-12-07

Coverage: papers newly posted, revised, or first indexed after the 2026-12-04 10:00 UTC radar. Deduplicated against prior radar session history and the 2026-12-04 radar note. All five are unreviewed preprints; results are author-reported. No new schizophrenia-specific paper met the methodological bar.

## 1. Measurement allocation and limits of transfer — READ NOW

**Citation:** Zhang T, Li Y, Liu J, Wang H, Sheng X, Cai H. *Measurement allocation and limits of transfer in cross-study single-cell perturbation prediction.* bioRxiv 2026.12.03.771076v1; posted 2026-12-04. https://doi.org/10.64898/2026.12.03.771076

- **Research problem:** What truly transfers across Perturb-seq studies, targets, and contexts, and how should a fixed experimental cell budget be allocated?
- **Method:** Harmonized independent screens; study-family Context-OOD, global Target-OOD, and Double-OOD splits; comparison to a source-scaled same-target mean; simulations/analyses of donor dispersion and local anchor perturbations.
- **Key result:** Learned models did not consistently beat the measured same-target baseline. Finite-cell sampling accounted for an estimated 64% of X-Atlas response energy. Eight local anchors × 32 cells in each query context recovered 78% of the gain over a donor mean attainable by fitting the held-out scale. The best development-panel prior model failed to beat zero response on 7,323 out-of-panel K562 targets.
- **What is new:** Treats measurement allocation and local calibration as part of model design, separating context transfer, target transfer, response accuracy, and target discrimination.
- **What is bad:** Results depend on the harmonization and selected models/metrics; local anchors reduce the appeal of fully zero-shot prediction; the abstract does not establish that the conclusions generalize to disease tissue, spatial context, or non-RNA endpoints.
- **Why it matters for AIVC:** This is a direct warning that architecture may contribute less than replicated same-target evidence, and that a small calibration panel in each donor/context could be more valuable than a larger pretrained model.
- **Future idea:** Optimize an SCZ donor-aware design over three arms—more donor contexts, local anchor perturbations, or reference-target coverage—and report separate Pareto curves for effect accuracy, target discrimination, calibration, and cost.

## 2. Zo-1 — READ NOW

**Citation:** Brilli D, Georgila M. *Retrieval, not pretraining: Zo-1 sets the state of the art in single-cell perturbation prediction.* arXiv:2612.04139v2 (2026; revised 2026-12-04). https://arxiv.org/abs/2612.04139v2

- **Research problem:** Whether large pretrained/deep models are necessary for unseen perturbation and cross-context response prediction.
- **Method:** A 0.52M-parameter closed-form retrieval-and-rescaling operator: kernel retrieval of related measured responses, reduced-rank context transfer, recentered flow for cell-level shape, count decoder, and a reliability/abstention head.
- **Key result:** Led 14/16 unseen-single-gene benchmark columns; won 86/92 paired cross-context comparisons against a released foundation model, 32/42 held-out Tahoe drug-dose comparisons against its few-shot arm, and all five zero-shot cell lines (Pearson delta 0.756 vs 0.597). Restricting to the half ranked most reliable raised mean Pearson delta from 0.503 to 0.732.
- **What is new:** Shows retrieval, low-rank transfer, and calibrated abstention can beat pretraining at tiny compute cost across genetic and chemical tasks.
- **What is bad:** State-of-the-art claims are benchmark- and released-model-dependent; retrieval may fail when no related measured response exists; transcriptomic benchmark wins do not establish mechanism, spatial propagation, donor causality, or functional prediction.
- **Why it matters for AIVC:** Zo-1 must become a mandatory baseline and design component. A graph transformer is not justified unless it beats retrieval under sealed donor × target × context holdouts and adds mechanistic/functional value.
- **Future idea:** Add graph-conditioned retrieval to the AIVC: retrieve measured perturbation programs by target/context similarity, let the transformer model only the residual, and abstain when graph/retrieval support is weak.

## 3. Ground-truth definitions decide the verdict — READ NOW

**Citation:** Dong Y, Yin M, Li M, et al. *How the ground truth is defined decides the verdict on a cell-perturbation foundation model.* bioRxiv 2026.12.04.771352v1; posted 2026-12-05. https://doi.org/10.64898/2026.12.04.771352

- **Research problem:** Ranked perturbation predictions are scored against thresholded gene signatures, but the ground-truth threshold and evaluable-gene count are often omitted.
- **Method:** Nineteen local CellGemma inferences in out-of-distribution reproductive toxicology, two ground-truth systems, three unrelated negative controls, three defensible signature definitions, and seed-level decomposition of predicted signal.
- **Key result:** The matched perturbation scored below the negative-control mean under all three definitions but not significantly. The same input scored 0.312, 0.743, and 0.528 across seeds. Under the prespecified definition only 13–27 genes were evaluable; 68–87% of predicted downregulated genes were already top-expressed inputs. Output decomposed into 42% shared baseline, 31% input-specific, and 27% non-reproducible signal.
- **What is new:** Demonstrates empirically that threshold choice, tiny evaluable sets, seed variability, and input echo can dominate a foundation-model verdict.
- **What is bad:** Narrow audit of one newly released model in two reproductive-toxicology systems; only three negative-control genes with three replicates each, so it diagnoses a failure mode rather than ranking the field.
- **Why it matters for AIVC:** Pre-specification of signature construction, nulls, seeds, evaluable genes, and input-echo controls is a scientific requirement. Otherwise a K99 claim can reverse under a defensible threshold change.
- **Future idea:** Build a threshold-robust SCZ evaluation card reporting full precision–recall surfaces, seed intervals, negative-target controls, input-expression echo, and results over all prespecified gene/program definitions.

## 4. CrispyDrug — READ NOW

**Citation:** Saab F, Melnychuk V, Schweisthal J, Feuerriegel S, Saur D. *CrispyDrug: A Causal Framework for Learning Shared Representations of Genetic and Chemical Perturbations.* arXiv:2612.06605v1 (2026). https://arxiv.org/abs/2612.06605v1

- **Research problem:** Genetic and chemical perturbations are usually modeled separately even when they act on shared cellular outcomes.
- **Method:** Learns joint effect-based perturbation representations while balancing representation with respect to intervention type, then uses genetic- and chemical-specific decoders; evaluates prediction and cross-perturbation retrieval.
- **Key result:** In large-scale K562 experiments, the authors report stronger prediction than existing perturbation models and a latent space that links genes and compounds by similarity of transcriptional effects.
- **What is new:** Explicitly unifies CRISPR and drug interventions in a shared effect space with a causal framing and type-balanced representation.
- **What is bad:** Evidence is confined to K562; the abstract gives no effect sizes or named comparator results. Balancing intervention type and learning from post-treatment expression do not by themselves identify causal mechanisms, and cross-donor/disease/spatial validation is absent.
- **Why it matters for AIVC:** A joint genetic–chemical action space could support therapeutic translation, but causal language should be reserved for intervention-validated transport and mediation, not representation alignment alone.
- **Future idea:** Learn gene–drug alignment in reference screens, then test whether SCZ risk-gene perturbations retrieve compounds that rescue donor-held-out neuronal transcriptomic and electrophysiological phenotypes.

## 5. CellFluent — SAVE

**Citation:** Li M, Wu D, Zhang Y, Mutiti S, Yeung-Levy S, Lundberg E, Fox EB. *CellFluent: Unifying Cell Image Understanding and Generation.* arXiv:2612.05394v1 (2026). https://arxiv.org/abs/2612.05394v1

- **Research problem:** Perturbation-conditioned cell-image generators map intervention identity directly to pixels, entangling phenotype knowledge and limiting unseen-intervention generalization.
- **Method:** Stanford-led mixture-of-transformers jointly learns microscopy VQA, localization, and generation; it first adapts on understanding tasks and explicitly routes generation through a text description of expected phenotype, with retrieval for unseen compounds.
- **Key result:** Matched a dedicated understanding model while improving localization by 11.3 GRIT, reduced generation FID by 62% for seen and 30% for unseen perturbations, and improved unseen mechanism-of-action macro-F1 by 8.7 points.
- **What is new:** Couples morphological reasoning and generation, using an interpretable phenotype bottleneck to separate reasoning from rendering.
- **What is bad:** Text phenotypes and nearest-compound retrieval may inject annotation or similarity shortcuts; image realism/MoA classification do not establish biological fidelity, causal morphology, transcriptomic consistency, or disease transfer.
- **Why it matters for AIVC:** It provides a concrete multimodal route beyond RNA and suggests an interpretable phenotype-program bottleneck for morphology, but it is not yet a virtual-cell mechanism model.
- **Future idea:** Add a morphology/program head to the SCZ AIVC and require cross-modal consistency: predicted RNA programs, cell images, neurite/synapse features, and electrophysiology must agree under held-out perturbations.

## Program implication

The dominant message is that evaluation and measurement design now matter more than architectural novelty. Make Zo-1 and measured-response transfer mandatory baselines; allocate budget to donor-diverse local anchors; pre-register threshold/null/seed audits; and let graph/transformer modules learn residual, mechanistic, spatial, and functional information that retrieval cannot supply. CrispyDrug motivates a shared gene–drug action space, while CellFluent motivates morphology as an additional testable output—not a replacement for functional validation.
