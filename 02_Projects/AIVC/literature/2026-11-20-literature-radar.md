---
tags: [AIVC, literature-radar, perturbation-prediction, dynamic-GRN, spatial-transcriptomics, causal-representation, flow-matching, cellular-world-model]
date: 2026-11-20
previous_cutoff: 2026-11-18T10:01:15Z
---

# AIVC Literature Radar — 2026-11-20

Compared against [[2026-11-18-literature-radar]] and searchable AIVC radar session history. None of ReliFlow, DRAFT, CIRCA, Horizon, or MitoWorld had been reported previously. All five were first submitted or posted on 2026-11-18 after the previous cutoff and are unreviewed preprints; results are author-reported.

## 1. ReliFlow — READ NOW

**Citation:** David J, Peng Y. *ReliFlow: Reliability-Calibrated Residual Transport for Combinatorial Single-Cell Perturbation Prediction.* arXiv:2611.23999v1, submitted 2026-11-18. https://arxiv.org/abs/2611.23999v1

- **Research problem:** Combination prediction confounds genuine interaction effects with error in the constituent single-perturbation estimates, especially when singles are sparse or withheld.
- **Method:** Training-only cross-fitting estimates gene-wise reliability of single effects. Reliability weights calibrate the additive source distribution and its covariance; conditional flow matching then decomposes transport into an analytic anchor correction plus a learned interaction-residual field. Sparse gene-interaction attention conditions the velocity network.
- **Key result:** On Norman, MAE improved from 0.142 to 0.131 when singles were seen and 0.198 to 0.178 when constituent singles were excluded. On ComboSciPlex A549, MAE improved from 0.191 to 0.176. Non-additive residual correlation improved from 0.574 to 0.638; reliability removal was the largest ablation loss.
- **What is new:** It explicitly treats uncertainty in estimated single effects as different from biological non-additivity and uses that distinction to construct the transport source.
- **What is bad:** Gains are moderate and limited to Norman and one A549 drug-combination split; there is no donor, neural, spatial, or disease transfer. The reported reliability–error association is not calibrated predictive uncertainty, and residual transport from unpaired cells is not an identified cell-level causal path. Training cost rose 19.4%.
- **Why it matters for AIVC:** A Biology + Perturbation Graph Transformer should not ask one network to absorb uncertain single effects and synergy indiscriminately. Reliability-aware additive and residual decomposition is a stronger comparator and design primitive than raw perturbation-token composition.
- **Future research idea:** In SCZ-relevant neural co-cultures, cross-fit single-gene effects by donor and guide, calibrate their reliability, then predict double perturbations with separate additive-correction and interaction heads. Evaluate residual delta, coverage, donor transfer, and graph-distance support.

## 2. DRAFT — READ NOW

**Citation:** Zhang Z, Santhi Sekhar P, et al. *DRAFT: graph-recurrent learning of dynamic gene regulatory networks along single-cell multi-omics trajectories.* bioRxiv 2026.11.17.767145, posted 2026-11-18. https://doi.org/10.64898/2026.11.17.767145

- **Research problem:** Static GRN methods miss network rewiring and temporal dependence during cell-fate transitions, while linear activity models can miss nonlinear regulation.
- **Method:** DRAFT combines graph attention with recurrent temporal memory over time-resolved scRNA/scATAC trajectories to infer changing GRNs and regulatory activity; it also supports nonlinear alignment of co-developing lineages and stage-specific communication analysis.
- **Key result:** Authors report higher accuracy and temporal smoothness in simulations; in mouse reprogramming and Drosophila spermatogenesis, inferred interactions were supported by independent ChIP-seq, perturbation, and Hi-C evidence. DRAFT nominated Mondo as an early germline regulator; germline-specific knockdown altered stem-cell number and expression of predicted targets kuz and mamo.
- **What is new:** The graph itself evolves through recurrent memory, and regulator activity is inferred from dynamic network structure rather than expression level alone, allowing activity to precede transcriptional peaks.
- **What is bad:** Single-cell trajectories reconstructed from destructive snapshots are not true longitudinal cell paths. Most validation is retrospective enrichment, simulation, and one fly knockdown; this does not establish genome-scale edge direction, human neural transfer, or intervention-response prediction. Temporal smoothness can reward oversmoothing.
- **Why it matters for AIVC:** This is close to a dynamic GAT branch for the proposed design and warns that a static prior graph may be biologically wrong across differentiation, disease state, and perturbation time.
- **Future research idea:** Learn donor-specific, time-varying DLPFC neuronal/glial GRNs from paired RNA/ATAC perturbation time courses, then test whether recurrent edge updates improve held-out perturbation deltas beyond static, rewired, and expression-only graphs; validate top time-leading edges prospectively.

## 3. CIRCA — READ NOW

**Citation:** Lovelace TC, Tung C-H, Enduru N, Zhao Z. *CIRCA learns identifiable cell- and niche-level programs and their interactions with tissue pathology from spatial transcriptomics.* bioRxiv 2026.11.17.767388, posted 2026-11-18. https://doi.org/10.64898/2026.11.17.767388

- **Research problem:** Spatial models can recover niches but nonlinear latent programs and their directed cell–microenvironment interactions are generally non-identifiable and unstable across runs.
- **Method:** CIRCA groups each cell, its k-nearest spatial neighborhood, and optional pathology measurements; group-specific encoders and a contrastive observed-versus-permuted-pair objective learn sparse directed interactions among latent factors under grouped causal-representation assumptions. Integrated Gradients maps factors to genes and pathways.
- **Key result:** CIRCA led biological accuracy in six of seven cell-resolution datasets and overall score in all five multi-section datasets. In AppNL-G-F mouse brain it recovered four plaque niches, region-varying disease-associated microglia, and highly reproducible pathology factors; in human colorectal cancer it retained patient-specific tumors while finding shared stromal niches.
- **What is new:** It supplies explicit identifiability conditions for joint cell/niche/pathology factors rather than treating attention weights or autoencoder latents as uniquely meaningful.
- **What is bad:** Guarantees rely on assumptions that may fail in real tissue; the authors explicitly state inferred interactions do not establish cause–effect in finite observational data. Samples are few, the brain case is mouse AD rather than human SCZ, and no held-out perturbation validates edge direction or counterfactuals.
- **Why it matters for AIVC:** CIRCA is a strong representation/graph-prior candidate, but not a perturbation simulator. It can help define stable cell, niche, and pathology factors for a DLPFC AIVC while exposing the danger of interpreting unconstrained graph attention as mechanism.
- **Future research idea:** Extend CIRCA with SCZ diagnosis, cortical layer, histopathology, and donor groups; retain only cross-donor reproducible factors and edges, then test whether they improve measured perturbation deltas versus generic kNN, ligand–receptor, and degree-matched rewired graphs.

## 4. Horizon — SAVE

**Citation:** Wang Z, Li J, Zhang Z, Zhou P. *Horizontal Flow Matching for Single-Cell Spatiotemporal Dynamics.* arXiv:2611.24764v1, submitted 2026-11-18. https://arxiv.org/abs/2611.24764v1

- **Research problem:** Independently sectioned spatial time courses have arbitrary rotation and translation; treating frame motion as biology corrupts inferred cell movement and tissue dynamics.
- **Method:** Horizontal flow matching learns molecular velocity, spatial velocity, and growth in Wasserstein–Fisher–Rao geometry while quotienting shared rigid motion. Endpoint correspondence and relative pose are jointly estimated; an equivariant transformer predicts dynamics from the tissue measure.
- **Key result:** Horizon beat WFR-FM and stVCR on most reconstruction metrics across four developmental/regenerative ST series and interpolated held-out stages. Ablations showed alignment drove shape gains, while projection suppressed accumulated rigid drift.
- **What is new:** It makes coordinate-frame invariance part of the dynamical objective, not just preprocessing, and combines it with a pure equivariant transformer over cells.
- **What is bad:** Correspondences remain inferred from unmatched snapshots; fixed endpoint couplings and developmental data do not identify intervention effects. Much of the geometric gain comes from alignment, not necessarily superior biological dynamics, and there is no disease, donor-transfer, or perturbation benchmark.
- **Why it matters for AIVC:** Any longitudinal spatial AIVC must separate section registration from biological motion. Horizon is a useful pure-transformer comparator and geometric safeguard, but not evidence that spatial transformers predict causal response.
- **Future research idea:** Add rigid-motion quotienting to matched SCZ organoid or cortical-slice perturbation time courses, then compare equivariant transformer, graph SDE, and registered nonspatial baselines under held-out time, donor, perturbation, and section-orientation tests.

## 5. MitoWorld — SAVE

**Citation:** Long T, Sun X, Han C, Ji Z, Wu YN, Luo J, Fan H, Liu D. *MitoWorld: A Stochastic World Model of the Single-Cell Cycle under Genetic Perturbation.* arXiv:2611.23953v1, submitted 2026-11-18. https://arxiv.org/abs/2611.23953v1

- **Research problem:** Endpoint and population models do not predict a tracked cell’s distribution of future morphologies or when it will divide after genetic perturbation.
- **Method:** A Gaussian-regularized latent state evolves through a gene-conditioned, reference-preserving Ornstein–Uhlenbeck transition learned from same-cell pairs. A state/age/gene-conditioned survival hazard predicts division, terminal transitions model condensation and daughter formation, and conditional diffusion renders images.
- **Key result:** On 325 held-out MitoCheck tracks spanning 17 knockdowns plus control, overall FID fell 34.6% and JEDi 45.6% versus the strongest baselines. Ninety-percent latent intervals achieved 89–90% coverage while being about 35–39% narrower than freely fitted-noise intervals; predicted cycle-length KS matched the model-based finite-sample reference.
- **What is new:** It treats paired live-cell trajectories as identifiable dynamic supervision and makes uncertainty and division timing separately testable, instead of calling an unpaired endpoint generator a world model.
- **What is bad:** Only known perturbations in one HeLa H2B-GFP dataset were tested; there is no unseen-gene, donor, transcriptomic, neural, or multimodal generalization. Nuclear morphology is a narrow state readout, rare large-nucleus growth is underestimated, and reference-model coverage does not prove biological calibration outside this dataset.
- **Why it matters for AIVC:** It highlights a major opportunity: combine destructive omics with paired live imaging so dynamics and uncertainty are anchored by true same-cell trajectories. This could make the AIVC more experimentally falsifiable than RNA-only endpoint prediction.
- **Future research idea:** Collect longitudinal morphology/organelle imaging in patient-derived neural co-cultures, terminate selected cells for RNA/protein profiling, and train a shared stochastic latent model that predicts division, morphology, and omic endpoints under unseen SCZ-risk perturbations with calibrated abstention.

## Screened but not selected

- **TF-iMG multimodal arrayed Perturb-seq** (Ju et al., bioRxiv 2026.11.16.767105, posted 2026-11-18) is a valuable rapid human microglia platform combining CRISPR, scRNA-seq, cytokines, and live imaging, but it is an experimental platform rather than an AIVC method and was displaced by the five more methodologically novel papers.
- **UPM v2** was posted November 18 but the paper was already reported in the 2026-10-28 radar; it was therefore not repeated.
- The November 19 Virtual Cell Challenge wrap-up is important field context but not a newly submitted research paper and was not substituted for a paper.

## Program implication

The strongest combined lesson is architectural separation: (1) calibrate support/reliability before interaction modeling, (2) allow GRNs to change with state and time, (3) distinguish stable cell/niche representations from causal perturbation models, (4) quotient nuisance geometry in spatial dynamics, and (5) seek paired longitudinal measurements wherever possible. For the current AIVC, the most defensible differentiator remains donor-held-out, disease-relevant neural perturbation prediction with explicit graph and context ablations—not graph complexity by itself.
