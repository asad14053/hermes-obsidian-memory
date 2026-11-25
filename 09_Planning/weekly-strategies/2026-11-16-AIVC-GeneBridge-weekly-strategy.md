---
type: weekly-research-strategy
projects: [AIVC, GeneBridge]
week_of: 2026-11-16
status: active
created: 2026-11-16
last_updated: 2026-11-16
confidence: medium
previous_strategy: "[[09_Planning/weekly-strategies/2026-11-09-AIVC-GeneBridge-weekly-strategy]]"
latest_nih_review: "[[02_Projects/AIVC/reviews/2026-11-15-NIA-K99-study-section-review]]"
latest_literature_radar: "[[02_Projects/AIVC/literature/2026-11-13-literature-radar]]"
---

# Weekly research strategy — AIVC / GeneBridge

## PI judgment

The scientific bottleneck is execution, not model ideation. The three prior gates remain undocumented as complete: there is no aging/AD COMMIT/NO-GO artifact, no frozen all-fold GeneBridge evidence package, and no executed AIVC baseline. The November 15 mock review therefore remains **Overall Impact 8/9 — STAGNANT**. GeneBridge is still the nearest publication and the best available preliminary-data route, but its DE counts, method ranking, donor inventory, folds, and current outputs remain historical or marked `VERIFY`.

The November 13 literature radar further weakens architecture-only novelty. SpaAxFormer is now a close spatial-transformer comparator, CellVocal shows why inferred signaling dynamics still need intervention validation, and the foundation-model boundary review reinforces support diagnostics and abstention. None changes this week's order: decide whether an NIA-eligible system exists, freeze the publishable GeneBridge evidence, then test whether spatial context adds reproducible measured-target information before building a GNN or transformer.

## #1 MUST DO — Close the NIA aging/AD premise-and-access gate

**SCIENTIFIC QUESTION**  
Does one accessible aging/AD-relevant neural or glial system support estimation and later validation of a defined context-by-perturbation response across independent biological units?

**WHY NOW**  
This is the fatal K99 feasibility gap and has survived multiple weekly plans without a decision. No grant framing, architecture diagram, or additional literature can compensate for the absence of one population, exposure, perturbation, endpoint, support structure, and assay-access route. A rigorous NO-GO is preferable to another week of ambiguity.

**HYPOTHESIS**  
At least one of no more than three candidate systems contains matched context/exposure and perturbation/control conditions at a usable dose and time, with independent biological-unit replication, a measured molecular endpoint, and a credible prospective or external validation route.

**EXPERIMENT**  
Time-box the audit to two working days. For at most three candidate systems, verify accession or written access; neural/glial population; aging/AD mechanism; context or exposure; perturbation and matched control; dose; time; donor/animal/culture identifiers; batch/platform; molecular and functional endpoints; raw/count availability; and validation access. Construct a context × perturbation × biological-unit support table and design matrix. Select exactly one system and estimand or issue NO-GO. Do not download full matrices until metadata and access pass.

**DATA REQUIRED**  
Sample-level metadata; assignment-unit identifiers; context/exposure, perturbation, control, population, dose, time, batch, and platform fields; endpoint definitions; raw/count access evidence; and written evidence for an independent dataset or feasible prospective assay. GeneBridge SCZ tissue cannot count as aging/AD perturbation evidence.

**MODEL / METHOD**  
Metadata and support audit; design-rank, overlap, aliasing, and weight-concentration checks; grouped-split plan; deployment-input declaration; and precision assessment at the true assignment unit. For an eligible repeated-measures system, prespecify a context-by-perturbation interaction with assay-appropriate likelihood and random effects. Full rank is necessary but not evidence of identification or adequate precision.

**BASELINE**  
Gate baseline: no eligible NIA design. If a system passes, preregister no-change/control mean, shared perturbation mean, nearest-context transfer, and additive ridge without an interaction before any AIVC architecture.

**METRIC**  
Primary: binary eligibility for an estimable context × perturbation response with matched controls, independent biological replication, practical overlap, protected testing, and a named validation route. Secondary: biological units per stratum, missing-control rate, context–cohort/platform aliasing, support concentration, projected interval width, and endpoint compatibility.

**SUCCESS CRITERION**  
By the end of working day two, save `02_Projects/AIVC/aging_AD_AIVC_premise_v1.md` ending in explicit **COMMIT** or **NO-GO**. COMMIT requires one frozen population, exposure/context, perturbation class, dose/time, estimand, verified support table, confounding/overlap audit, grouped split plan, molecular and functional endpoints, simple baselines, precision rule, and named validation route. A documented NO-GO with the minimum collaborator-generated pilot also completes the priority.

**FAILURE INTERPRETATION**  
If no system passes, the current evidence cannot support the proposed NIA context-dependent perturbation premise. Do not pool incompatible cohorts, relabel observational tissue as intervention evidence, or silently redefine the SCZ program. Failure to issue either decision within the time box is an execution failure, not scientific uncertainty.

**EXPECTED OUTPUT**  
One decision artifact with COMMIT or NO-GO and either an executable benchmark contract or a precise minimum-data/access request for a collaborator.

**COMPLEXITY:** MEDIUM  
**K99 VALUE:** 10/10  
**PUBLICATION VALUE:** 6/10

## #2 SHOULD DO — Freeze and execute the GeneBridge disease-effect preservation benchmark

**SCIENTIFIC QUESTION**  
When measured Xenium genes are masked and imputed, does the final GeneBridge method preserve donor-level SCZ diagnosis-effect direction and magnitude across cortical layers without generating spurious disease associations?

**WHY NOW**  
GeneBridge is the nearest publishable asset and the most credible evidence of independent work in human cortical spatial genomics. Its current numerical summaries and ENVI leadership are not yet auditable. Reconstruction metrics alone cannot justify disease-discovery claims from imputed genes, and the recent Delta Gap warning makes response/effect-space evaluation more important than global expression agreement.

**HYPOTHESIS**  
Across every eligible held-out Xenium gene in all three frozen folds and the same donor × layer units, the final verified method preserves measured SCZ coefficients better than the strongest simple or nonspatial baseline while maintaining calibrated donor-level null behavior.

**EXPERIMENT**  
Freeze prediction paths and checksums, software/model versions, the actual method panel, all three fold manifests, the complete 24-donor reference inventory, the 23-donor analysis cohort, Br6432 exclusion, and every other exclusion. Aggregate measured and imputed expression to identical donor × layer units. Freeze one transformation, eligible-gene universe, diagnosis contrast, covariates, repeated-donor method, and multiplicity family after rank/confounding checks. Fit the identical model to measured data and each verified method. Bootstrap donors for uncertainty and use covariate-aware donor-level diagnosis resampling for null calibration; repeat outcome-based gene selection inside each resample.

**DATA REQUIRED**  
Measured 300-gene Xenium data; predictions for every verified method; three fold manifests; complete donor and exclusion metadata; diagnosis, age, sex, layer, run/slide, and QC fields; software/model versions; current logs; checksums; and a separately harmonized reference-paper gene universe.

**MODEL / METHOD**  
Use one estimable repeated-donor model, provisionally `expression ~ Dx + scale(Age) + Sex + layer + donor random effect`, implemented with software that supports the final outcome distribution. Add run or slide only if prespecified and estimable; do not include both by habit. Use donor bootstrap and donor-level covariate-aware null resampling, never cell- or layer-level resampling as if those were independent donors.

**BASELINE**  
Measured held-out genes are ground truth. Comparators: training-derived layer-specific gene mean, one verified nonspatial imputation baseline, SpaGE if present in current outputs, and every method actually represented in the frozen panel. Do not assume the remembered six-method list or ENVI's historical lead.

**METRIC**  
Primary: Spearman correlation between measured and imputed SCZ diagnosis coefficients across the complete eligible held-out-gene universe. Secondary: sign concordance, coefficient RMSE, calibration slope/intercept, donor-bootstrap intervals, fold stability, discovery overlap under frozen thresholds, and diagnosis-resampling false-positive/discovery behavior.

**SUCCESS CRITERION**  
Deliver the all-fold, all-method package regardless of outcome. Claim disease-effect preservation only if the final method exceeds the strongest simple/nonspatial baseline on the primary metric, the donor-bootstrap 95% interval for the improvement is above zero, concordance is positive without material systematic calibration bias, and null resampling shows no excess discoveries at the declared threshold. Report every method, fold, and eligible gene.

**FAILURE INTERPRETATION**  
Good reconstruction with weak, unstable, or biased diagnosis-effect concordance means imputed genes should not support SCZ discovery claims. A changed winner or inconsistent donor/fold inventory indicates pipeline-version instability and blocks manuscript figures. A complete negative benchmark remains publishable as a measurement-validity result if the design and null controls are sound.

**EXPECTED OUTPUT**  
Verified method/version/checksum table; donor/exclusion/fold manifest; frozen analysis specification; measured-versus-imputed coefficient figure and table; donor-bootstrap and null-calibration report; manuscript-ready conclusion; and evidence-backed updates to [[02_Projects/GeneBridge/experiments-and-results]].

**COMPLEXITY:** MEDIUM  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 10/10

## #3 OPTIONAL — Run the first measured-target spatial-context value test

**SCIENTIFIC QUESTION**  
Does local multicellular context improve prediction of measured held-out Xenium targets in unseen donors beyond intrinsic identity, design covariates, target-independent assay nuisance, and simple pooled context summaries?

**WHY NOW**  
AIVC has no executed benchmark. SpaAxFormer and other close comparators make another architecture scientifically premature; the first result must establish whether spatial context contains donor-transportable information at all. This priority starts only after Priority #2 freezes the donor, exclusion, method, and gene-fold manifests.

**HYPOTHESIS**  
Cell-type-stratified local measured-expression summaries contain reproducible information beyond intrinsic state and target-independent nuisance; their protected-test gain exceeds pooled/multiscale baselines and support-matched shuffle nulls and is not driven by one donor, layer, density regime, or technical field.

**EXPERIMENT**  
Split donors before normalization, feature construction, nuisance estimation, feature selection, or tuning. Use measured Xenium inputs and measured targets only and exclude the focal cell from all neighborhood summaries. Freeze nuisance variables, radii, cell-type strata, minimum-neighbor rules, and one pathway/module endpoint without protected-test outcomes. Under identical nested donor-grouped folds and tuning budgets, compare identity/design only, identity/design plus nuisance, pooled fixed-radius context, simple multiscale context, and cell-type-stratified context. Run within-stratum shuffles and support-matched replacements on the frozen model. Fit a small residual MLP only if the stratified linear model first beats every simpler comparator.

**DATA REQUIRED**  
Measured Xenium expression and coordinates; cell type and layer; donor, run, slide, density, morphology/QC metadata; locked exclusions and gene folds; target-independent nuisance definitions; and pathway/module definitions frozen without final-test information.

**MODEL / METHOD**  
Regularized multi-output regression with nested donor-grouped tuning: M0 uses identity and design; MQ adds target-independent nuisance; MQE adds context. Evaluate paired donor-level loss reduction. Nuisance adjustment is a sensitivity analysis, not causal identification; replacement tests evaluate predictive reliance under a chosen replacement distribution, not biological mechanism.

**BASELINE**  
Training-fold global mean; cell-type/layer mean; M0; MQ; MQ plus unstratified pooled context; and MQ plus fixed multiscale context. Exclude graph models, transformers, conditional VAEs, foundation-model branches, perturbation embeddings, and attribution modules from this pilot.

**METRIC**  
Primary: donor-averaged protected-test loss and paired donor-level loss reduction for cell-type-stratified MQE versus the strongest eligible baseline. Secondary: per-gene Spearman correlation and RMSE, calibration, donor/layer stability, empirical shuffle-null percentile, technical-field alignment, radius/density sensitivity, and replacement response.

**SUCCESS CRITERION**  
Advance richer context modeling only if stratified context improves over the strongest nuisance-aware simple baseline, the donor-bootstrap 95% interval for paired improvement excludes zero and exceeds a practical threshold frozen from control/replicate variability before final testing, the gain exceeds the 95th percentile of the support-matched shuffle null, and no single donor, layer, density regime, or technical field explains it. Retain the MLP only if it adds protected-test value over the linear context model.

**FAILURE INTERPRETATION**  
A precise null with functioning controls argues against the selected targets and scales as an AIVC context benchmark. Gains reproduced by shuffles or technical fields indicate leakage, assay structure, or proxy use. A gain confined to one donor or layer indicates poor transport. Failed controls make the result inconclusive. None of these outcomes establishes or refutes perturbation causality.

**EXPECTED OUTPUT**  
Versioned data contract and experiment-registry entry; locked manifests; leakage/nuisance audit; all baseline predictions; donor-level paired-loss and shuffle-null figures; subgroup-stability table; update to [[02_Projects/AIVC/experiments-and-results]]; and an explicit advance/stop/inconclusive decision.

**COMPLEXITY:** MEDIUM  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 9/10

## STOP / deprioritize

**Stop architecture expansion and broad literature accumulation this week.** Do not implement a GNN, graph transformer, SpaAxFormer-like axial transformer, CellVocal-like dynamics head, conditional VAE, multimodal integration branch, foundation-model interface, or interpretation module. These additions have low immediate scientific value because they do not decide NIA feasibility, validate the GeneBridge manuscript claim, or show that spatial context improves measured-target prediction. Resume architecture comparisons only after Priority #3 produces a leakage-resistant positive gap.

## Evidence used

- [[02_Projects/AIVC/current-state]]
- [[02_Projects/AIVC/overview]]
- [[02_Projects/AIVC/experiments-and-results]]
- [[02_Projects/AIVC/todo-and-next-actions]]
- [[02_Projects/AIVC/literature/2026-11-13-literature-radar]]
- [[02_Projects/AIVC/reviews/2026-11-15-NIA-K99-study-section-review]]
- [[02_Projects/GeneBridge/current-state]]
- [[02_Projects/GeneBridge/methods]]
- [[02_Projects/GeneBridge/experiments-and-results]]
- [[02_Projects/GeneBridge/todo-and-next-actions]]
- [[09_Planning/active-tasks]]
- [[09_Planning/unanswered-questions]]
- [[09_Planning/weekly-strategies/2026-11-09-AIVC-GeneBridge-weekly-strategy]]
