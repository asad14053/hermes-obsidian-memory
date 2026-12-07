---
type: nih-review
project: AIVC
mechanism: NIA K99/R00
status: critical-review
created: 2026-11-28
last_updated: 2026-11-28
overall_impact: 8
comparison_status: GETTING WEAKER
confidence: medium
previous_review: "[[02_Projects/AIVC/reviews/2026-11-22-NIA-K99-study-section-review]]"
new_project_results_verified: false
material_update: true
---

# AIVC as a potential NIA K99/R00 — November 28 review

## Verdict and comparison

**Overall Impact: 8/9. Status: GETTING WEAKER relative to November 22.** The documented program remains noncompetitive as an NIA K99/R00. The score does not worsen because the major weaknesses were already severe: no selected aging/AD system, no executable response estimand, no verified intervention or assay access, no AIVC benchmark, no frozen GeneBridge evidence package, and no committed training or independence plan. Relative competitiveness nevertheless weakened because those gates remain open while November 23–27 literature added stronger simple baselines and sharper audits of count shortcuts, multimodal integration, spatial composition, representations, and graph claims.

This is a provisional document-based mock review, not an NIH decision or funding forecast. Overall Impact is not an arithmetic average of criterion scores. Absence from the vault does not prove that work is absent elsewhere, but undocumented work cannot support an application.

| Dimension | November 22 | November 28 |
|---|---|---|
| Aging/AD premise and access | No completed COMMIT/NO-GO | Still absent; no `aging_AD_AIVC_premise_v1.md` found |
| AIVC execution | No confirmed benchmark | Unchanged; [[02_Projects/AIVC/experiments-and-results]] still reports no finalized result set |
| GeneBridge evidence | Historical results marked `VERIFY` | Unchanged; [[02_Projects/GeneBridge/current-state]] reports no verified all-fold package through November 27 |
| Literature/competition | Architecture-only novelty already weak | Weaker: BiPert/GAIN-style simple baselines plus count, discordance, composition, representation, and graph audits raise the burden of proof |
| Funding intelligence | November 20 output was `[SILENT]` | November 27 funding run explicitly failed for lack of web/filesystem tools; current NOFO, eligibility, and deadline status remain unverified |
| Career development | Named commitments absent | Unchanged |
| Independence | Ownership and portable R00 resources absent | Unchanged |
| Overall Impact | 8 | **8** |

## Evidence base and limits

Reviewed evidence included:

- AIVC: [[02_Projects/AIVC/overview]], [[02_Projects/AIVC/current-state]], [[02_Projects/AIVC/project-outline]], [[02_Projects/AIVC/goals]], [[02_Projects/AIVC/datasets]], [[02_Projects/AIVC/methods]], [[02_Projects/AIVC/experiments-and-results]], [[02_Projects/AIVC/important-decisions]], and [[02_Projects/AIVC/todo-and-next-actions]].
- GeneBridge: [[02_Projects/GeneBridge/overview]], [[02_Projects/GeneBridge/current-state]], [[02_Projects/GeneBridge/datasets]], [[02_Projects/GeneBridge/methods]], [[02_Projects/GeneBridge/experiments-and-results]], and [[02_Projects/GeneBridge/todo-and-next-actions]].
- Research, learning, and planning: [[01_Research/research-overview]], [[05_Learning/important-papers]], [[05_Learning/learning-goals]], [[09_Planning/active-tasks]], [[09_Planning/unanswered-questions]], [[09_Planning/future-plans]], and [[09_Planning/weekly-strategies/2026-11-23-AIVC-GeneBridge-weekly-strategy]].
- Career context: [[00_Profile/identity-and-career]] and [[00_Profile/collaborators-and-roles]].
- Comparison and monitoring: [[02_Projects/AIVC/reviews/2026-11-22-NIA-K99-study-section-review]], [[02_Projects/AIVC/literature/2026-11-27-literature-radar]], [[02_Projects/AIVC/literature/important-literature]], and the November 27 NIA K99 Funding Radar conversation.

The requested `05_Papers_and_Learning/` and `09_Open_Loops/` folders do not exist; their canonical equivalents, `05_Learning/` and `09_Planning/`, were searched. The November 27 funding run reported that it could not verify official sources because it lacked web and filesystem tools. This is a monitoring coverage gap, not evidence that NOFOs, eligibility rules, deadlines, or NIA priorities were unchanged.

No raw matrices, current HPC outputs, protected predictions, laboratory records, power calculations, signed mentor commitments, assay-access letters, ownership agreements, or portable-resource commitments were audited. The November 23–27 papers are primarily unreviewed preprints with author-reported results; they are competitive context and design constraints, not applicant-generated evidence.

# SIGNIFICANCE — 7

## Why should NIA care?

NIA could care about a narrow biological problem: **whether a defined aging- or AD-associated neural microenvironment changes a defined cellular response, and whether that context-by-perturbation interaction predicts vulnerability, resilience, or treatment failure across independent biological units.** That would connect context-dependent response modeling to aging biology.

The current program still does not establish this chain:

```text
aging/AD state or exposure
  -> defined vulnerability or resilience mechanism
  -> bounded perturbation with matched controls
  -> prespecified molecular response
  -> consequential functional endpoint
  -> independent biological replication
  -> controlled or orthogonal validation
```

No single population, exposure, perturbation, dose/time, molecular endpoint, functional endpoint, assignment unit, support table, or validation route is frozen. “AI Virtual Cell,” “universal representation,” multimodal integration, graph attention, and counterfactual simulation are methods or labels, not an NIA-relevant biological premise.

## Aging, AD, and neurodegeneration fit

The fit remains aspirational. Donor age, an AD-labeled atlas, plaque proximity, disease-gene enrichment, or an aging-sensitive latent factor would not by itself establish an aging mechanism or a context-dependent response. A competitive proposal needs one system in which the aging/AD context, perturbation, control, response, and validation path are jointly observable or experimentally accessible.

The repeated two-day premise-and-access gate has not produced either COMMIT or NO-GO. That is now an execution problem. If no eligible system exists, the correct NIA decision is NO-GO for the present formulation and a precise request for the minimum collaborator-generated pilot—not another architecture.

## Does SCZ help or make the proposal unfocused?

SCZ helps as evidence of preparation: human DLPFC spatial genomics, donor-aware cohort analysis, cortical-layer modeling, metadata recovery, imputation evaluation, and disease-effect analysis. A bounded GeneBridge or AIVC measured-target context benchmark could demonstrate technical competence.

SCZ hurts if it becomes a co-equal disease aim in an NIA application without an aging mechanism. [[01_Research/research-overview]], [[02_Projects/AIVC/goals]], and [[00_Profile/identity-and-career]] identify schizophrenia as the demonstrated disease focus; the user-supplied expanded AIVC diagram explicitly includes SCZ/NTC. None of that is aging/AD preliminary evidence. In an NIA application, SCZ should be prior preparation or a limited transport stress test, not a second biological program.

# INNOVATION — 7

## What is genuinely novel?

The defensible innovation is not another graph-transformer or multimodal decoder. It would be:

> **Prospective recovery and controlled validation of a context-by-perturbation response in one aging-relevant human neural system, with measured-target evaluation, biological-unit holdouts, reliability-aware decomposition, explicit support boundaries, calibrated uncertainty, and abstention outside validated conditions.**

A second defensible innovation would be an evaluation framework that separates:

- final-state reconstruction from perturbation-delta recovery;
- shared perturbation effects from context-specific interactions;
- composition changes from within-cell-type state changes;
- biological context from assay and spatial nuisance;
- multimodal concordance from biologically meaningful discordance;
- model reliance from mechanism;
- conditional prediction from identified intervention effects; and
- supported prediction from extrapolation.

These are potentially important. At present they are plans.

## What already exists?

The supplied design combines established components: foundation-model or scVI identity embeddings, cell-type-stratified and multiscale neighborhood features, cross-attention, perturbation embeddings, interaction terms, multimodal alignment, conditional generative decoding, and attention-based attribution.

Recent competitive context further narrows architecture-only novelty:

- **BiPert** supplies a closed-form low-rank shared-perturbation/context-loading baseline for unseen-context transfer ([arXiv:2611.31227v1](https://arxiv.org/abs/2611.31227v1)).
- **GAIN** uses measured single effects plus a learned interaction residual, creating a strong baseline before complex combination models ([bioRxiv 2026.11.20.768136v1](https://doi.org/10.64898/2026.11.20.768136)).
- The **count/value audit** reports that narrow value tracks and simple cell-level count summaries preserve much apparent foundation-model performance, making depth and detection shortcuts mandatory controls ([bioRxiv 2026.11.24.768376](https://doi.org/10.64898/2026.11.24.768376)).
- **scOnion** treats RNA–ATAC disagreement as potentially informative rather than forcing a single shared latent ([bioRxiv 2026.11.24.769043](https://doi.org/10.64898/2026.11.24.769043)).
- **SCATTER** explicitly separates spatial composition from within-cell-type state ([arXiv:2611.34798v1](https://arxiv.org/abs/2611.34798v1)).
- **BioScore** audits what internal features represent rather than relying only on downstream accuracy ([arXiv:2611.34930v1](https://arxiv.org/abs/2611.34930v1)).
- Spatial process networks, SpaDAG, and CASPER increase available graph hypotheses but do not turn observational edges into intervention evidence.

These results are author-reported and not reproduced here. Their relevance is that they raise the comparator and audit standard.

## What sounds incremental?

Unless tied to a unique estimand and protected biological validation, the following remain incremental:

- “multimodal virtual cell” or “world model”;
- “universal representation”;
- hierarchical, axial, or cross-attention;
- graph transformer, dynamic GRN, or process-level graph;
- conditional VAE, diffusion, or flow matching;
- pathway-informed or foundation-model embeddings;
- forced cross-modal alignment;
- attention-based interpretability;
- uncertainty without added error information and calibrated coverage; and
- counterfactual input substitution without intervention identification.

## Claims reviewers will challenge

1. **Universal representation:** no validated scope, invariance, or transport boundary.
2. **Counterfactual or causal prediction:** changing an observational environment embedding is not an identified intervention.
3. **Dynamics from snapshots:** inferred trajectories are not same-cell longitudinal observations.
4. **Attention or graph edges as mechanism:** predictive reliance and observational structure do not establish regulation, communication, or mediation.
5. **Unseen-perturbation generalization:** gains may reflect target similarity, shared response, pretraining exposure, or target-aware calibration.
6. **Foundation-model value:** count, depth, detection, and gene identity may explain gains; matched PCA, linear, mean, ridge, and narrow-value controls are required.
7. **Multimodal integration:** forced alignment may erase disease- or state-specific discordance.
8. **Spatial-context value:** may reflect layer, density, composition, morphology, capture gradients, segmentation, or tissue quality.
9. **Therapeutic prioritization:** requires protected prospective or orthogonal validation tied to a consequential endpoint.

# CENTRAL HYPOTHESIS

No finalized NIA-specific central hypothesis is documented. The identity–environment concept in [[02_Projects/AIVC/project-outline]] is not sufficiently testable because it does not select one aging/AD population, one exposure, one perturbation class, one assignment unit, one endpoint, or one validation system.

## ONE STRONG CENTRAL HYPOTHESIS — proposed, not adopted

> **In one prespecified aging/AD-relevant human neural or glial population, a defined microenvironmental exposure modifies the response to a bounded perturbation class; baseline niche programs predict this context-by-perturbation interaction across held-out biological units beyond intrinsic state, cell composition, target-independent technical nuisance, and a reliability-calibrated low-rank shared perturbation effect, and controlled manipulation reproduces the predicted direction of a prespecified molecular program and functional endpoint.**

This is falsifiable. A precise negligible interaction or a controlled manipulation producing a reproducibly opposite effect would refute the premise. Inadequate overlap, weak manipulation, insensitive endpoints, or insufficient precision would be inconclusive. If a simple additive or low-rank model succeeds and a graph/transformer adds no protected-test value, the biological premise may survive while the architecture claim fails.

# SPECIFIC AIMS

No finalized Specific Aims page was found. A defensible structure remains:

| Aim | Question | Measurable output | Failure resilience |
|---|---|---|---|
| **K99 Aim 1: establish one aging/AD context-dependent response** | Does baseline context predict a prespecified perturbation response across independent biological units beyond intrinsic state, composition, nuisance, and shared response? | Frozen data contract and estimand; support table; grouped splits; simple and low-rank baselines; interaction estimate; uncertainty; leakage audit | Retain the simplest supported model; distinguish a precise null, inadequate information, and failed controls |
| **K99 Aim 2: experimentally test one context × perturbation interaction** | Does controlled manipulation reproduce the predicted molecular and functional effects? | Manipulation checks; independent biological replicates; frozen prediction; molecular and functional endpoints | Include an independently justified positive control so the assay remains informative if Aim 1 ranking fails |
| **R00 direction: define transport and failure boundaries** | Where do validated response rules transfer across donors, aging/disease contexts, perturbations, and assays? | External test; support-distance diagnostics; calibrated uncertainty; abstention rule | Launch with the simple validated model if complex architecture fails |

The aims are logically connected but not yet feasible. Aim 2 must not be only “validate the top hit from Aim 1,” because then both aims fail together. The R00 must survive architecture failure and should center on repeated prediction–validation cycles, transport, and explicit failure boundaries.

Do not add atlas construction, SCZ discovery, portal development, harmonization, imputation, multimodal pretraining, unseen-perturbation prediction, dynamic GRNs, and prospective rescue as required K99 deliverables. That would be breadth without a central mechanistic question.

# APPROACH — 8

## Modeling assumptions

- Cell identity must remain sufficiently stable over the intervention window; activation, senescence, degeneration, differentiation, and strong perturbation can violate this.
- Identity embeddings may encode diagnosis, exposure, batch, tissue quality, protected outcomes, or post-exposure mediators.
- Disjoint input and target genes do not establish identity–environment disentanglement.
- A zero perturbation vector is a parameterization, not a matched biological control.
- The conditional-VAE posterior, prior, likelihood, and treatment of `L_identity` remain underspecified.
- The attention equations and sparsity penalty remain underspecified. L1 on normalized nonnegative softmax weights would be constant, although the actual penalty has not been selected.
- Environment-only, perturbation-only, and joint queries need separate empirical support.
- RNA–ATAC agreement is not always desirable; discordance can be biology, assay noise, or both and requires explicit reliability modeling.
- Observational graphs, co-expression, pathways, process annotations, ligand–receptor compatibility, velocity, and latent direction do not establish causal edges.
- Response diversity, global correlation, temporal smoothness, and reconstruction can reward noise, unchanged genes, identity recognition, or oversmoothing.

## Estimand and identification

The application must distinguish:

```text
Conditional prediction: E[Y | C=c, E=e, P=p, X=x]
Input contrast:         m(c,e1,p,x) - m(c,e0,p,x)
Intervention effect:    E[Y(e1,p)-Y(e0,p) | C=c, X=x]
Interaction:            E[(Y(e1,p)-Y(e1,p0))
                          -(Y(e0,p)-Y(e0,p0))]
```

The PDF's identity-matched environment swap compares different cells and does not provide paired counterfactual truth. Static tissue can support conditional prediction but not, by itself, identify an environmental intervention. Unpaired Xenium, Visium, snRNA-seq, and Perturb-seq datasets do not identify environment-by-perturbation interactions merely because a joint decoder ingests them. Full-rank regression supports algebraic estimability, not causal identification, overlap, or precision.

## Data limitations and confounding

- No canonical AIVC training or validation dataset is selected.
- No matched donor/section inventory connects the proposed modalities.
- Shared donor labels do not establish section registration.
- Context, diagnosis, aging/disease state, cohort, platform, dose, time, and batch may be aliased.
- Thousands of cells do not replace independent donors, animals, cultures, clones, transductions, or perturbation batches.
- Neighborhood composition must be separated from within-cell-type state.
- Density, morphology, layer, segmentation, capture field, and tissue quality may be nuisance, mediator, or biology. Adjustment is a sensitivity analysis, not proof of causality.
- Count depth, detection rate, and gene identity can dominate high-dimensional embeddings.
- Postmortem SCZ tissue cannot supply perturbation timing, matched untreated outcomes, or aging/AD intervention evidence.
- GeneBridge method ranking, complete donor inventory, fold manifests, and current outputs remain unfrozen or marked `VERIFY`.

## Leakage risks

- Split biological units and linked modalities before normalization, imputation, feature selection, module discovery, alignment, nuisance estimation, and tuning.
- Use measured targets as primary truth; imputed-target agreement may reproduce the imputation teacher.
- Exclude the focal cell from neighborhood summaries and test segmentation spillover.
- Define deployment-available inputs. Post-treatment neighborhoods cannot predict an otherwise unobserved response if they already contain that response.
- Avoid outcome-derived nuisance variables and total counts containing held-out targets.
- Separate target-aware calibration from protected final testing.
- Declare known foundation-model pretraining overlap; unknown exposure remains a limitation.
- Use donor-, clone-, culture-, animal-, or perturbation-batch-disjoint splits as appropriate; random cell splits are inadequate.
- Estimate reliability, shared-response decomposition, modality concordance, and residual structure within training folds.
- Register and align sections without protected target outcomes.

## Baselines and ablations

Before graph, transformer, conditional VAE, diffusion, flow matching, or foundation-model expansion, compare under identical nested biological-unit splits:

```text
M0:  response ~ intrinsic state + design
MQ:  response ~ intrinsic state + design + target-independent nuisance
MQE: response ~ intrinsic state + design + target-independent nuisance + context
```

Also require:

- no-change/control mean;
- shared perturbation mean;
- measured-single additive response where available;
- reliability-weighted additive response;
- BiPert-style low-rank shared perturbation plus context loading;
- GAIN-style measured-single plus interaction residual for combinations;
- cell-type/layer mean;
- nearest-context and centered transfer;
- additive/ridge and a strong small MLP;
- pooled fixed-radius, simple multiscale, and cell-type-stratified context;
- 2-, 4-, and higher-dimensional count/value tracks with depth-equalized and thinned-count controls;
- RNA-only, ATAC-only, shared-latent, and discordance-aware multimodal controls; and
- composition-only versus within-cell-type-state models.

Use refitted context removal to test incremental information and frozen-checkpoint replacement or shuffling to test predictive reliance under a specified replacement distribution. Neither establishes mechanism. Graph priors require distance-, degree-, accessibility-, and spatial-gradient-matched nulls. Representation claims require direct audits of measured response programs and rare states, not only supervised probes or aggregate accuracy.

## Statistical weaknesses

For an eligible controlled design, estimate the interaction at the true assignment unit:

```text
Delta_d,e,p = mean(Y_d,e,p) - mean(Y_d,e,p0)
I_p = E_d[Delta_d,e1,p - Delta_d,e0,p]
Y_d,b,r = beta0 + betaE*E + betaP*P + betaEP*(E*P)
          + gamma_batch + b_d + epsilon_d,b,r
```

The proposal must specify assignment unit, repeated measures, dose/time, interference assumptions, random effects, multiplicity family, practical effect size, and inconclusive outcomes. Report biological-unit effects and intervals. Repeated folds are not independent replication. State whether uncertainty conditions on fixed held-out predictions or refits the complete training and model-selection procedure.

Separate final-state accuracy, shared perturbation response, context-specific interaction recovery, composition change, uncertainty/error ranking, and functional consequence. Delta-space direction and amplitude should be primary response diagnostics; global expression correlation is secondary. Compare prediction error with replicate reliability where possible. Establish metric sensitivity with positive and negative controls before interpreting failure.

## Weak validation and generalization

The PDF's cell-level matched split is vulnerable to donor leakage and does not validate a counterfactual. Donor holdout alone is insufficient when assay, cohort, diagnosis, context, or perturbation remain confounded. Generalization claims require independent biological-unit holdouts, external assay or cohort testing, support-distance diagnostics, calibrated uncertainty, and an abstention policy.

The support registry should include donor, diagnosis, cell type, developmental or aging state, perturbation, dose, time, assay, and spatial context. Paired trajectories can support dynamic claims; actual perturbations can test response direction. AIVC has no documented applicant-accessible aging/AD system providing either.

## Biological validation gap

No aging/AD perturbation assay, organoid, primary-cell, ex vivo, or in vivo validation route is documented. A credible K99 pilot requires successful manipulation, independent biological replication, a prespecified molecular program, and a functional phenotype. Institutional capability or another laboratory's publication does not establish candidate access, protected effort, intellectual ownership, or R00 portability.

# PRELIMINARY DATA

## WHAT I ALREADY HAVE

1. **Human cortical spatial-genomics preparation:** a documented 24-donor Xenium reference inventory, 23-donor working cohort after one exclusion, donor-by-layer pseudobulk infrastructure, metadata recovery, and SCZ analysis experience. Key numerical summaries remain historical and marked `VERIFY`.
2. **Held-out-gene evaluation design:** three folds balanced by expression, dispersion, detection, and Moran's I, with reconstruction and spatial metrics. Final manifests and the actual current method panel still require verification.
3. **Traceable historical GeneBridge outputs:** job identifiers, DE summaries, and a reported ENVI lead are recorded, but they are not a frozen current evidence package.
4. **Concrete AIVC design artifacts:** the UR/VI outline and multimodal diagram define intended components and evaluation ideas. They are not implementation or performance data.
5. **A rigorous planned evaluation framework:** grouped splits, leakage controls, nuisance sensitivity, simple baselines, composition controls, graph nulls, delta-space metrics, reliability decomposition, support boundaries, and failure branches are documented. Planning quality is not preliminary biological evidence.

## WHAT IS STILL MISSING

1. One aging/AD population, exposure/context, perturbation class, dose/time, response estimand, functional endpoint, and verified access route.
2. A completed COMMIT or NO-GO premise artifact with biological-unit support, confounding/overlap audit, and validation plan.
3. Any executed AIVC baseline or context-ablation result with frozen manifests, protected predictions, uncertainty, and controls.
4. A frozen GeneBridge method/version/checksum package, complete donor inventory, current outputs, disease-effect preservation analysis, and null calibration.
5. Measured context-by-perturbation evidence and an orthogonal or prospective validation route.
6. Power or precision evidence at the true assignment unit.
7. Named training mentors, assessable milestones, assay-access commitments, intellectual ownership, and portable R00 resources.

Architecture diagrams, literature summaries, proposed experiments, and unverified historical numbers are not preliminary data.

# CAREER DEVELOPMENT — Investigator 6; Environment 5

A credible K99 transition is **from observational spatial genomics and imputation to experimentally grounded, measurement-aware response modeling under context shift.** “Learn GNNs and transformers” is generic technical upskilling and does not explain why a mentored award is required.

| Training gap | Required commitment | Assessable milestone |
|---|---|---|
| Aging/AD biology | Named aging/AD co-mentor and structured mechanistic training | Defensible biological system, exposure, endpoint, and limits |
| Perturbation and functional assays | Assay mentor, documented access, candidate responsibility, protected effort | Manipulation/variance pilot and replicated validation |
| Causal identification and transport | Design-specific quantitative mentorship | Support/confounding audit, uncertainty, external test, abstention rule |
| Measurement-aware spatial modeling | Assay-error and reproducibility expertise | Leakage-resistant measured-target benchmark |
| Independence and leadership | Ownership agreement, grantsmanship, mentoring/supervision plan | Candidate-controlled R00 launch package |

Only Jian Hu is documented as the current advisor. No named aging/AD co-mentor, assay mentor, assay-access commitment, competence milestone, or ownership agreement was found. Reviewers would not understand what expertise is unavailable in the current environment, who supplies it, how progress is assessed, how the training differs from the mentor's program, or why a K99 is required instead of an ordinary collaboration.

# INDEPENDENCE

A durable independent question is: **when do tissue environments alter cellular responses, and where do those response rules fail to transfer?** That could become a laboratory program. As documented, AIVC can still look like a technical extension of the mentor's spatial-integration program. The source document's “Thrust 3” label does not establish candidate ownership.

The application must document:

- candidate-owned aims, software, benchmarks, and biological questions;
- which datasets and methods remain with the mentor;
- written permission to continue the work after transition;
- portable assay partnerships and minimum R00 resources;
- intellectual separation from the mentor's integration program; and
- an R00 launch experiment that does not require remaining in the postdoctoral laboratory.

## Can this become an independent program?

- **R01:** yes only after a replicated context-dependent mechanism and consequential endpoint; the current record is not there.
- **NSF CAREER:** plausible if the contribution is generalizable measurement-aware inference, transport, uncertainty, or benchmark design paired with an education plan; this is not an eligibility determination.
- **Faculty laboratory:** plausible if one scientific question organizes repeated prediction–validation cycles across a bounded set of systems. A catalog of diseases, modalities, and architectures is not a laboratory identity.

## ONE-SENTENCE FUTURE-LAB VISION

> **My laboratory will develop and experimentally test measurement-aware models of how tissue environments shape cellular responses in aging human neural systems, with explicit limits on transfer across donors, contexts, perturbations, and assays.**

This is a proposed NIA-oriented vision, not an approved replacement of the canonical SCZ-centered AIVC program.

# NIH-STYLE SCORES

Scale: 1 best, 9 worst.

| Criterion | Score | Main reason |
|---|---:|---|
| **Overall Impact** | **8** | Aging/AD premise/access, executed evidence, biological validation, and training/independence remain unresolved |
| **Significance** | **7** | No selected aging/AD mechanism, population, endpoint, or functional consequence |
| **Investigator** | **6** | Relevant spatial-genomics preparation; targeted development, assay competence, and ownership remain undocumented |
| **Innovation** | **7** | Close prior art covers most components; validated context-dependent response and transport boundaries remain the plausible differentiators |
| **Approach** | **8** | No eligible response system or executed benchmark; identification, leakage, reliability, precision, and validation risks remain |
| **Environment** | **5** | Institutional resources may be strong, but specific mentors, assay access, commitments, and portable resources are undocumented |

**Status: GETTING WEAKER.** The score remains 8 because the application-level deficiencies were already major. The relative position worsened because no project evidence or feasibility decision was added while new work raised the baseline and audit standard for low-rank transfer, interaction decomposition, count/value encoding, multimodal integration, composition/state separation, representation claims, and graph interpretation.

# TOP 3 STRENGTHS

1. Human cortical spatial-genomics experience with donor, layer, metadata, imputation, and disease-analysis infrastructure.
2. A concrete identity–environment concept that can be reduced to bounded, falsifiable, measured-target experiments.
3. A potentially independent niche in validated context-dependent response, measurement reliability, and transport boundaries—conditional on execution, ownership, assay access, and experimental validation.

# TOP 3 MAJOR RISKS

1. **Fatal NIA fit and feasibility risk:** no selected aging/AD question with verified response data, independent biological-unit support, and executable validation access.
2. **Claim–evidence mismatch:** observational prediction, imputation, input substitution, inferred dynamics, graph priors, multimodal alignment, latent factors, or attention may be overinterpreted as causal or mechanistic response evidence.
3. **Execution and independence risk:** the comparator field is advancing while the first benchmark, frozen GeneBridge package, targeted training, ownership, and portable R00 plan remain absent.

# TOP 3 EXPERIMENTS I SHOULD PRIORITIZE

## 1. Aging/AD premise-and-access feasibility gate

Audit no more than three candidate systems and select exactly one or issue NO-GO. Verify population, aging/AD exposure, perturbation and control, dose/time, independent biological units, assay, molecular and functional endpoints, raw-data access, overlap/confounding, protected testing, and validation route. Do not download full matrices before metadata and access pass.

## 2. GeneBridge disease-effect preservation and null-calibration benchmark

Freeze donor inventory, exclusions, methods, versions, checksums, gene folds, transformation, repeated-donor model, and multiplicity family. Compare measured and imputed SCZ diagnosis coefficients across every eligible held-out gene and method, with donor-level uncertainty and covariate-aware null resampling. Report every method, fold, gene, and negative result. This is the nearest route to auditable applicant-generated evidence, but it remains SCZ evidence.

## 3. Nuisance-aware measured-target spatial-context value test

On locked GeneBridge donor and gene-fold manifests, compare identity/design, target-independent nuisance, pooled context, simple multiscale context, and cell-type-stratified context on measured targets. Use fold-local preprocessing, focal-cell exclusion, composition/state controls, donor-level paired losses, depth/detection controls, support-matched shuffles or replacements, and technical-field sensitivity. Label this SCZ conditional-prediction engineering—not aging/AD, perturbation, counterfactual, or causal evidence.

# NUMBER-ONE ACTION THIS WEEK

**Close the aging/AD premise-and-access gate with COMMIT or NO-GO.** Create `02_Projects/AIVC/aging_AD_AIVC_premise_v1.md` containing exactly one population, context/exposure, perturbation class, dose/time, response estimand, biological-unit support table, matched controls, permitted inputs, overlap/confounding audit, grouped split plan, primary molecular and functional endpoints, simple baselines, precision rule, and named validation route. If no candidate is eligible, record NO-GO and define the minimum collaborator-generated pilot. Do not substitute another architecture, literature review, or aims draft.
