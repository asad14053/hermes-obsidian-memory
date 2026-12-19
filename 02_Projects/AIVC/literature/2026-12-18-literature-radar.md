---
tags: [AIVC, literature-radar, perturbation-prediction, single-cell-foundation-models, graph-neural-networks, experimental-design]
date: 2026-12-18
previous_radar: 2026-12-16
---

# AIVC Literature Radar — 2026-12-18

Coverage: bioRxiv/arXiv records posted after the 2026-12-16 10:00 UTC radar, deduplicated against the 2026-12-16 radar (Macro, FusePert, HEISN, external-state programs, spatial patch-seq) and earlier radar notes. The five highest-value records were all posted on bioRxiv on 2026-12-17. No new schizophrenia-specific or spatial-AIVC paper met the top-five methodological bar. All are unreviewed preprints; quantitative claims are author-reported unless described as a critical audit.

## 1. Cells are not sentences — READ NOW

**Citation:** Xue Z, Gao Y, Jia Y, Casale FP, Theis FJ, Wang W, Kotlarz D. *Cells are not sentences: rank-based tokenization in single-cell foundation models limits the capture of gene regulation.* bioRxiv 2026.12.16.774671v1 (2026). https://doi.org/10.64898/2026.12.16.774671

- **Research problem:** Why do rank-tokenized single-cell foundation models perform well on cell classification yet add little for GRN inference and perturbation prediction?
- **Method:** Separates gene rank co-occurrence from expression co-variation and tests which geometry rank-tokenized transformers learn; evaluates simulated GRN recovery, real ChIP-seq interactions, state-dependent CRISPRi effects, and perturbation-response prediction against expression-aware and simple statistical baselines.
- **Key result:** Rank-tokenized transformers align mainly with rank co-occurrence, recover simulated GRNs near chance, recover real ChIP-seq interactions only comparably to atlas-scale PCA/co-occurrence, and fail to improve perturbation prediction over a mean baseline; external gene knowledge adds substantially more.
- **What is new:** It gives a mechanistic explanation for a recurring benchmark failure: language-style ranking erases amplitude/co-variation information needed to learn regulatory effects.
- **What is bad:** The abstract reports few effect sizes; ChIP and simulated GRNs are incomplete proxies for context-active causal regulation, and the tested settings do not establish failure for every transformer or every quantitative encoding.
- **Why it matters for AIVC:** A pure gene-sentence backbone is a poor default for GeneBridge/AIVC. Quantitative expression, signed perturbation deltas, graph provenance, and state-dependent edge recovery should be first-class objectives, with rank-tokenization treated as an ablation rather than assumed biological representation.
- **Future idea:** Train matched rank-tokenized, count-aware, and signed-delta graph-transformer variants; pre-register state-specific CRISPR edge recovery and held-out response direction as primary tests, not cell annotation.

## 2. K-Nexus — READ NOW

**Citation:** Zhao Z, Li B, Sano A, Kalluri R. *K-Nexus predicts perturbation-responsive single-cell expression distributions through gene-to-cell AI modeling.* bioRxiv 2026.12.15.774442v1 (2026). https://doi.org/10.64898/2026.12.15.774442

- **Research problem:** Predict heterogeneous post-perturbation distributions for unseen genetic interventions without letting unchanged genes dominate training.
- **Method:** GO-based GNN perturbation encoding plus propagation through a prior regulatory graph; control-expression modulation; multi-head attention from gene to cell; energy-score distributional training with response-aware weighting. Evaluation uses six perturbation datasets, random perturbation holdouts, cross-cell-line adaptation, and retrospective immune-evasion ranking.
- **Key result:** Reports the strongest or near-strongest DEG-focused distribution metrics against eight comparators. In held-out K562, control-only adaptation was best or second-best across metrics and roughly 10% of K562 perturbations approached the best observed fine-tuned performance. Eighteen selected melanoma immune-evasion candidates contained 5/18 FDR-significant hits versus 7/108 overall (4.29-fold enrichment; P=0.0013), recovering CD58, STAT1 and JAK1 and nominating CCT3.
- **What is new:** Closely matches the proposed gene-to-cell AIVC: biological graph encoding, context modulation, attention aggregation, and an objective focused explicitly on responsive genes and distributions.
- **What is bad:** Perturbation splits are random rather than pathway/graph-distance/donor holdouts, so GO/regulatory neighborhoods can make unseen targets biologically near-seen. Attention enrichment is not causal interpretation. Candidate ranking is retrospective and partly uses a viability regressor trained on measured viability; CCT3 is not prospectively validated. Evidence remains cancer-cell-line based.
- **Why it matters for AIVC:** It raises the baseline for a Biology + Perturbation Graph Transformer. Novelty must now come from provenance-specific graph gates, disease/donor/spatial conditioning, double-OOD evaluation, and functional validation—not graph-plus-attention alone.
- **Future idea:** Rebuild the evaluation with perturbations held out by pathway and graph distance, plus donor × diagnosis holdouts; compare GO/regulatory graphs with shuffled, degree-matched, retrieval, and no-graph controls before applying the design to SCZ neurons.

## 3. Dose moves the output, not the accuracy — READ NOW

**Citation:** Dong Y, Li M, Wang Q, Yin M, Xie C, Li L. *Dose moves the output, not the accuracy: a pre-registered in-domain test of a cell-perturbation foundation model.* bioRxiv 2026.12.16.774690v3 (2026). https://doi.org/10.64898/2026.12.16.774690

- **Research problem:** Does CellGemma use a numeric concentration field as a biological dose rather than merely as a prompt token that changes output?
- **Method:** Pre-registered in-domain audit using the bundled Tahoe decoder/A549 baseline; only concentration varies across six doses (0.04–10 µM) for 40 L1000 compounds, 546 generated responses, multiple seeds, weak controls, and a same-dose-versus-other-dose matching endpoint.
- **Key result:** The dose-matching advantage was 0.0023 (95% CI −0.0024 to 0.0071; P=0.145; 23/40 positive). Dose changed outputs much more than seed (extreme-dose Jaccard 0.112 versus seed Jaccard 0.602), yet accuracy remained near chance and flat (mean AUC 0.515; mean within-compound dose correlation −0.057).
- **What is new:** It distinguishes conditioning sensitivity from conditioning validity. A model can react strongly to a covariate while failing to encode its biological meaning.
- **What is bad:** This is one released model, decoder, cell line, 24-hour L1000 assay, down-gene readout, and finite compound set; it diagnoses CellGemma's concentration field, not every dose-aware perturbation model.
- **Why it matters for AIVC:** Donor, diagnosis, dose, time, cell type, and spatial context tokens must each pass counterfactual semantic tests. Showing that outputs change when a token changes is not evidence that the model learned the covariate.
- **Future idea:** Create an AIVC condition-validity suite: monotonic/non-monotonic dose matching, time ordering, donor swap, diagnosis swap, and spatial-neighborhood swap, each scored against matched experimental contrasts and negative-control permutations.

## 4. PertVC — READ NOW

**Citation:** Liu G, Wang T, He H, et al. *PertVC: biologically informed prediction of single-cell transcriptional responses to genetic perturbations.* bioRxiv 2026.12.16.774720v1 (2026). https://doi.org/10.64898/2026.12.16.774720

- **Research problem:** Improve generalization to unseen single and combinatorial perturbations, especially the sparse DEG signal that whole-transcriptome metrics can hide.
- **Method:** Multi-source prior-guided perturbation encoding plus DEG-aware learning and a multidimensional metric-selection/generalization analysis emphasizing perturbation coverage.
- **Key result:** Reports state-of-the-art overall performance over deep and linear baselines across public single-gene and combinatorial benchmarks and coherent responses for functionally related targets; the abstract provides no effect sizes, uncertainty, named splits, or per-baseline results.
- **What is new:** Treats prior encoding, DEG-sensitive learning, metric discrimination, and coverage analysis as one virtual-cell framework.
- **What is bad:** Evidence currently visible at abstract level is not auditable enough to establish the size or source of gains. The design overlaps FusePert and K-Nexus, and high perturbation coverage may favor interpolation among related targets rather than true target/context OOD transfer.
- **Why it matters for AIVC:** PertVC is another signal that prior-guided DEG-aware prediction is becoming crowded. GeneBridge must specify what is unique—likely disease-context residuals, spatial propagation, uncertainty/abstention, or independent function—and use coverage- and graph-distance-stratified evaluation.
- **Future idea:** Plot performance against nearest training perturbation in graph, sequence, and measured-response space; require gains over retrieval/linear baselines within every distance stratum and reserve entire SCZ-relevant pathways for testing.

## 5. Small screens hide cellular interaction dimensionality — SAVE

**Citation:** Galgoczi G, Vona I. *Why small gene screens hide the high-dimensional structure of cellular gene interactions.* bioRxiv 2026.12.16.774718v1 (2026). https://doi.org/10.64898/2026.12.16.774718

- **Research problem:** Why do small pairwise screens make cellular genetic interactions appear low-dimensional, and how should genes be sampled to expose generalizable structure?
- **Method:** Derives an exact finite-sample formula linking observed effective dimension to concentration of interactions on sites/pairs; compares protein and cellular systems and tests complex-diverse sampling for prediction in yeast, K562 and Jurkat.
- **Key result:** At small samples both protein and cell systems appear below dimension three, but at n=1,045 the protein remains near three while the cell reaches 30. Sampling the same number of genes across separate complexes raises yeast dimension from 2.78 to 5.88 and improves unmeasured-pair prediction in K562, but gains are weak or absent in Jurkat.
- **What is new:** Shows mathematically that apparent low-dimensionality can be a screen-design artifact; pathway/complex diversity, not only screen size, determines which interaction modes become learnable.
- **What is bad:** The biological evidence is limited and context-dependent, the theory does not itself identify causal pathways, and improved K562 prediction does not transfer consistently to Jurkat or disease-relevant primary cells.
- **Why it matters for AIVC:** A compact perturbation panel concentrated on one pathway can falsely support a low-dimensional latent-state claim and train a brittle model. K99 experiments should maximize regulatory-complex and cell-context coverage rather than only adding replicates around familiar targets.
- **Future idea:** Select SCZ perturbations by maximizing coverage across synaptic, chromatin, immune, metabolic, and glial-neuronal modules under a fixed budget; compare this design with random and risk-score-only panels on held-out combination prediction.

## Program implication

The immediate design update is: avoid rank-only cell sentences; focus training and evaluation on quantitative, state-dependent perturbation signal; treat graph-plus-attention as a crowded baseline; audit whether every context token has the intended biological semantics; and allocate perturbation experiments across regulatory modules so the learned interaction space is not artificially low-dimensional.
