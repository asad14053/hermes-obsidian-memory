---
tags: [AIVC, literature-radar, perturbation-prediction, spatial-transcriptomics, causal-ML, GRN]
date: 2026-12-09
previous_radar: 2026-12-07
---

# AIVC Literature Radar — 2026-12-09

Coverage: papers first listed by arXiv on 2026-12-08 or 2026-12-09, after the 2026-12-07 radar. Deduplicated against the 2026-12-07 radar note and prior radar session history. Four are new preprints; the small-model paper is an arXiv preprint of an accepted AAAI-27 Main Technical Track paper. No new schizophrenia-specific paper met the methodological bar.

## 1. Small-model zero-shot perturbation prediction — READ NOW

**Citation:** Mukhtarov Y, Sharipov A, Molybog I. *A Small-Model Approach to Zero-Shot Perturbation Response Prediction.* arXiv:2612.12026v1 (2026); accepted AAAI-27 Main Technical Track. https://arxiv.org/abs/2612.12026v1

- **Research problem:** Is large generative pretraining necessary for compositional zero-shot prediction when a perturbation is known in other cell lines and the target cell line is known under other perturbations, but their pair is unseen?
- **Method:** Predicts the perturbation-response vector rather than full post-treatment expression, then adds it to measured control cells. It combines measured responses from other cell lines using kernel ridge regression, per-gene ridge regression, a small neural network, and protein embeddings.
- **Key result:** Average rank was 8.43 across seven Virtual Cell Challenge metrics versus 9.29 and 10.00 for two published generative comparators. It also ranked above six controlled baselines in H1 and K562. Adding each of three additional foreign-cell-line datasets worsened average rank. Oracle response direction was about four times more valuable than oracle magnitude.
- **What is new:** A strong small-model result that identifies response direction and context relevance—not model size—as key bottlenecks.
- **What is bad:** Every held-out perturbation had a measured response in at least one source cell line, so this is not unseen-target prediction. Evidence is mainly H1/K562 and transcriptomic; it does not address donor heterogeneity, spatial propagation, functional phenotype, or disease validity.
- **Why it matters for AIVC:** It reinforces that retrieval/transfer and simple residual models must be mandatory baselines. A graph transformer should be used only if it adds donor-, spatial-, mechanistic-, or functional value beyond these components.
- **Future idea:** Build a relevance-gated response-transfer baseline for SCZ neurons that learns when to borrow from each source context, predicts only the residual with the graph transformer, and explicitly decomposes direction versus magnitude error.

## 2. SpatialCausal — READ NOW

**Citation:** Asiaee A, Ma S, Sarkar H. *Disentangling the causal roles of cell state and abundance in spatial omics.* arXiv:2612.11625v1 (2026). https://arxiv.org/abs/2612.11625v1

- **Research problem:** Spatial analyses often conflate a change in neighboring-cell functional state with a change in cell-type abundance and can mistake spatial autocorrelation or optical/segmentation bleed for communication.
- **Method:** SpatialCausal separates fixed-composition sender-state shifts from reference-explicit cell-type replacement. It combines double machine learning, donor- or spatially buffered cross-fitting, block-aware standard errors, overlap diagnostics, lineage-negative contamination controls, and held-out spatial CRISPR validation.
- **Key result:** Across 2,000 simulations on real tissue geometries, spatial-block standard errors reduced clustering-induced false positives from 70.8% to 10.4%; using 15–75 μm outer-ring neighbors reduced bleed-induced calls from 100% to 7.6%. In colorectal tumors, neighboring T-cell activity tracked epithelial IDO-1 in 21 of 23 evaluable patients more consistently than T-cell abundance.
- **What is new:** Defines state and abundance interventions separately and turns spatial leakage, overlap, bleed, and experimental perturbation validation into one causal workflow.
- **What is bad:** Observational estimates still depend on measured-confounding and interference assumptions; some single-slide effects are explicitly non-identifiable. The applications are tumor-centric and this is an inference framework, not a generative perturbation model.
- **Why it matters for AIVC:** A spatial graph edge or attention weight is not evidence of intercellular causality. The SCZ AIVC should distinguish neighbor identity, abundance, activity, direct contact, and paracrine distance and validate them under donor/spatial holdouts.
- **Future idea:** In DLPFC, estimate oligodendrocyte/microglial state effects on neuronal programs at fixed neighborhood composition, then test whether these causal spatial features improve held-out perturbation prediction beyond proximity graphs.

## 3. Laminar tissue embedding fields — READ NOW

**Citation:** Heidari E, Tinati M, Jin D, Balazadeh-Meresht V, Calafato D, Stegle O, Gerstung M. *Laminar: Querying Biology at Any Scale with Tissue Embedding Fields.* arXiv:2612.12003v1 (2026). https://arxiv.org/abs/2612.12003v1

- **Research problem:** Cell-, patch-, and niche-level spatial models commit to a fixed unit before the biological query and lose transcript-level molecular geometry.
- **Method:** Assigns a contextual unit-vector embedding to every measured transcript; arbitrary regions are represented by additive pooling and normalization at query time. Laminar combines a local transcript GATv2 graph with a quadtree spatial Transformer and multi-scale JEPA/abundance objectives, with interaction cost linear in transcript count.
- **Key result:** Pretrained on 22.2 billion transcripts from 632 iST sections (96.8 million cells), the frozen encoder was evaluated against 14 methods on seven cell-, multicellular-, and tissue-core tasks. Laminar had the best mean rank and was the only model in the top three on all seven.
- **What is new:** A query-independent spatial field supports transcript-to-tissue analysis without re-encoding and avoids treating segmentation or one neighborhood radius as biologically intrinsic.
- **What is bad:** The evidence is representation transfer, not perturbation prediction, causality, dynamic response, or prospective discovery. Its 95M-parameter encoder and billion-transcript pretraining are heavy, and superiority by task rank/Elo does not establish disease-mechanism fidelity.
- **Why it matters for AIVC:** It is a strong alternative to a fixed cell graph for the spatial backbone. For SCZ DLPFC, multi-scale fields could prevent one arbitrary neighborhood definition from determining the result, but they must beat simple multi-radius niche features under donor holdout.
- **Future idea:** Freeze Laminar-like multi-scale spatial fields and train a perturbation residual head that predicts cell-intrinsic and neighborhood-mediated effects separately, with ablations at transcript, cell, laminar, and cortical-layer scales.

## 4. MILCS local causal discovery — SAVE

**Citation:** Liu X, Li Z, Xie F, Zeng Y, Zhang H, Zhang K, Cai R. *Local Causal Discovery from Multiple Interventional Datasets with Latent Variables.* arXiv:2612.10686v1 (2026). https://arxiv.org/abs/2612.10686v1

- **Research problem:** Recover direct causes and effects around a target from multiple intervention datasets when intervention targets may be unknown, latent confounders exist, and the target itself may be intervened on.
- **Method:** MILCS recursively learns dataset-specific local Markov-blanket structures and integrates intervention-induced differences to prune false adjacencies and orient a partial local graph.
- **Key result:** The authors prove correctness under their assumptions and report accurate synthetic recovery with substantially fewer conditional-independence tests than global baselines, plus practical protein-signaling and single-cell perturbation applications; the abstract does not provide quantitative real-data gains.
- **What is new:** Combines local rather than genome-wide causal discovery with multiple unknown-target interventions and latent variables.
- **What is bad:** Guarantees rely on standard causal-discovery and conservative-intervention-family assumptions; output remains partially oriented. Real biological validation is limited, and the method discovers structure rather than predicting response magnitude or function.
- **Why it matters for AIVC:** A target-centered causal subgraph may be a better and more auditable prior than a large generic GRN for SCZ risk genes, especially when screens differ in interventions and hidden context.
- **Future idea:** Infer uncertainty-aware local causal neighborhoods around SCZ risk genes across Perturb-seq screens, then compare MILCS-derived graph priors with STRING/GRN priors in donor-held-out response prediction.

## 5. Differential geometry of GRNs — SAVE

**Citation:** Landsittel JA, Salmon GL, Phillips R, Mani M. *A differential geometry of gene regulatory networks.* arXiv:2612.12288v1 (2026). https://arxiv.org/abs/2612.12288v1

- **Research problem:** Conventional cell-state landscapes assume conservative gradient flow, but asymmetric gene regulation generally produces non-conservative trajectories.
- **Method:** Represents GRN dynamics as metric-gradient flow, G(x)·dx/dt = −∇φ(x), and derives exact metric–landscape decompositions for linear systems, Hill/thermodynamic mutual repression and activation, and coherent feed-forward loops.
- **Key result:** Nontrivial state-space metrics qualitatively and quantitatively alter differentiation trajectories, timing, and noise while retaining a decreasing landscape; the results are analytical demonstrations rather than a predictive benchmark.
- **What is new:** Bridges mechanistic GRNs and Waddington-like landscapes without forcing asymmetric regulatory dynamics into Euclidean gradient descent.
- **What is bad:** The work is theory on low-dimensional motifs, with no learned estimator for high-dimensional single-cell data, no held-out perturbation benchmark, and no disease validation.
- **Why it matters for AIVC:** A dynamical AIVC should not silently assume that cell-state transitions are conservative or symmetric. This gives a principled language for testing whether a learned graph/transformer transition field misses rotational or path-dependent biology.
- **Future idea:** Estimate local Jacobians from time-resolved Perturb-seq, quantify symmetric versus antisymmetric components, and test whether a learned state-dependent metric improves held-out trajectory and combination-perturbation prediction.

## Program implication

The new literature strengthens a modular AIVC design: (1) response-transfer/retrieval as the primary baseline; (2) an explicit relevance gate before borrowing across contexts; (3) a multi-scale spatial field rather than one fixed neighborhood graph; (4) causal state-versus-abundance diagnostics and spatial leakage controls; and (5) a non-conservative dynamical test before claiming a biologically meaningful cell-state landscape. Architectural novelty alone remains insufficient.
