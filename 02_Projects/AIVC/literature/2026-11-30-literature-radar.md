# AIVC Literature Radar — 2026-11-30

Cutoff: after the 2026-11-27 10:07 UTC radar. Deduplicated against the prior radar output. Four papers were posted after that cutoff; Gowri et al. is a late-indexed, high-priority 2026-11-26 publication not present in the prior radar.

## 1. RELAY — dense response transfer for unseen perturbations

- **Citation:** Zheng H, Yin S, Bie Y, et al. *Transferring Dense Response Contrasts to Distinguish Unseen Perturbations.* arXiv:2611.37414v1 (2026).
- **URL:** https://arxiv.org/abs/2611.37414v1
- **Decision:** READ NOW
- **Problem:** Predict differential-expression and direction labels for unseen genetic and chemical perturbations.
- **Method:** Establishes a training-only per-target-gene prior; RELAY anchors on training gene means and transfers dense signed/magnitude response contrasts through a biological-knowledge kernel before calibration.
- **Key result:** The gene prior alone reached DE Macro-F1 0.8814 and beat all tested LLM/expression predictors. RELAY reached DE/DIR Macro-F1 0.8941/0.8722 and improved within-gene balanced accuracy by 4.65/4.41 points over the strongest baseline; it also led on an unseen cell line and unseen compounds.
- **New:** Shows retrieval LLMs mostly copy related training outcomes rather than reason mechanistically, then turns dense response reuse into a strong lightweight model.
- **Bad:** Gains over the already-dominant gene prior are modest; PerturbQA classification is not cell-distribution generation, causal mechanism recovery, donor transfer, or spatial response prediction.
- **AIVC implication:** The Biology + Perturbation Graph Transformer must beat a gene-prior + dense-kernel-transfer baseline under within-gene and context-held-out metrics, not merely global DE scores.
- **Future idea:** Use RELAY as the cross-fitted base predictor and train the graph transformer only on donor-, diagnosis-, and cell-state-specific residual contrasts, with abstention by graph/support distance.

## 2. Human-steered recursive improvement / VenusCell

- **Citation:** Wang Z, Yuan J, Zhou B, Li J. *Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign.* arXiv:2611.37759v1 (2026).
- **URL:** https://arxiv.org/abs/2611.37759v1
- **Decision:** READ NOW
- **Problem:** Sustain automated model improvement when the true Virtual Cell Challenge grader is scarce, expensive, and hidden.
- **Method:** Praxist-RA couples an autoresearch harness, a learned local proxy for the official grader, and brief human steering; VenusCell was iteratively developed for one month.
- **Key result:** Official validation rose 0.1041→0.2342; final ranks were top 8.4% validation and 12.6% test. Proxy–official correlation rose 0.24→~0.8; interpreting official results helped more than proposing methods. Estimated cost was $7,703.
- **New:** A month-long, leaderboard-grounded study of human–agent research under rationed biological evaluation rather than a short autonomous demo.
- **Bad:** Top-12.6% is useful but not state of the art; repeated proxy adaptation risks leaderboard overfitting, and one challenge cannot establish biological validity, reproducibility, or causal generalization.
- **AIVC implication:** Build a local evaluator that reproduces hidden/held-out criteria and spend human effort on failure interpretation, but keep a sealed donor/dataset test set to prevent proxy gaming.
- **Future idea:** Run a preregistered AIVC autoresearch campaign where agents may optimize only cross-validation proxies while donor × target × diagnosis × spatial-context test blocks remain sealed until milestone reviews.

## 3. Noise-aware causal graph discovery

- **Citation:** Sajadi M. *Marginal Independence and Sensitivity-Adjusted Residual-Covariance Testing under Additive Measurement Error.* arXiv:2611.37736v1 (2026).
- **URL:** https://arxiv.org/abs/2611.37736v1
- **Decision:** SAVE
- **Problem:** Classical conditional-independence tests and PC graphs produce false edges when conditioning variables are measured with error.
- **Method:** Derives confounder-leakage envelopes from directional SNR bounds, a noise-aware residual-covariance separation test with finite-sample Type-I guarantees, and cross-fitted Noise-Aware PC (NA-PC).
- **Key result:** On synthetic DAGs, Sachs single-cell cytometry, and multi-sensor data, NA-PC controlled false-positive edges where unadjusted procedures failed; theory gives skeleton consistency and collider orientation under degree-bounded graphs.
- **New:** Treats measurement error as a sensitivity-bounded causal-discovery problem rather than pretending noisy molecular measurements are exact.
- **Bad:** Requires externally certified SNR bounds; power is formally non-identifiable for observationally equivalent latent structures; evidence is not transcriptomic perturbation benchmarking and comes from a single-author preprint.
- **AIVC implication:** RNA/ATAC/protein noise can create apparent GRN edges, so graph priors should carry assay-specific reliability and sensitivity ranges rather than binary confidence.
- **Future idea:** Estimate donor/assay directional SNR from technical replicates and compare PC, NA-PC, and perturbation-validated edges before supplying the graph to the AIVC transformer.

## 4. TAOK1–YAP1 cortical-organoid mechanism

- **Citation:** John S, Zhou Y, Marciniak DM, et al. *TAOK1 restrains cerebral cortex size and determines neural progenitor fate through YAP1 suppression.* bioRxiv 2026.11.27.769681 (2026).
- **URL:** https://doi.org/10.64898/2026.11.27.769681
- **Decision:** SAVE
- **Problem:** Explain how pathogenic TAOK1 loss alters human cortical growth and cell fate.
- **Method:** Disease-variant cortical organoids, quantitative phosphoproteomics, single-cell transcriptomics, patient-derived deletion cells, and pharmacological YAP–TEAD inhibition.
- **Key result:** Catalytically inactive TAOK1 increased progenitor proliferation and organoid growth, reduced inhibitory YAP1 phosphorylation, sustained nuclear YAP1/TEAD activity, and prematurely produced astrocytic and inhibitory-neuronal populations; YAP–TEAD inhibition reduced proliferation and pathway targets.
- **New:** Connects genotype→phosphosignaling→cell-state composition→pharmacological rescue in a human cortical model.
- **Bad:** One rare neurodevelopmental mechanism is not schizophrenia; organoid maturation, donor diversity, electrophysiology, and spatial organization are limited, and rescue is pathway-level rather than full phenotypic reversal.
- **AIVC implication:** This is a strong validation template: predict both molecular and cell-composition consequences, then test an intervention that should reverse them.
- **Future idea:** Train on control and TAOK1 states, hold out YAP–TEAD rescue, and test whether multimodal AIVC predictions recover phosphoproteomic targets, lineage shifts, and rescue direction across donors.

## 5. Measurement-noise scaling law (late-indexed)

- **Citation:** Gowri G, Sadalski I, Raviv D, et al. *A measurement noise scaling law for cellular representation learning.* Nature Machine Intelligence (2026). DOI: 10.1038/s42256-026-01332-7.
- **URL:** https://www.nature.com/articles/s42256-026-01332-7
- **Decision:** READ NOW
- **Problem:** Determine how measurement noise, dataset scale, and model capacity jointly limit biological representation learning.
- **Method:** Fits >2,000 models across gene expression, protein sequence, and imaging; uses mutual information with auxiliary signals and derives a logarithmic noise-scaling law with noise-sensitivity and capacity metrics.
- **Key result:** Single-cell transcriptomic representations remain noise-limited at current signal-to-noise levels; transformers were more noise-robust but less performant than variational autoencoders in the tested transcriptomic setting.
- **New:** Makes experimental fidelity a quantitative scaling axis alongside data and compute.
- **Bad:** Representation mutual information is not perturbation-response accuracy; architecture rankings may depend on objective/data, and the law does not by itself identify which biological signals are lost.
- **AIVC implication:** More cells or a larger graph transformer may not help if DLPFC/scRNA measurements are noise-limited; sequencing depth and replicate design should be treated as model-design variables.
- **Future idea:** Fit task-specific noise curves for SCZ perturbation prediction and optimize a fixed budget across donors, perturbations, cells per condition, and UMI depth before choosing architecture scale.
