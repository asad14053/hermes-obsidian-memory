---
type: weekly-research-strategy
projects: [AIVC, GeneBridge]
week_of: 2026-11-23
status: active
created: 2026-11-23
last_updated: 2026-11-23
confidence: medium
previous_strategy: "[[09_Planning/weekly-strategies/2026-11-16-AIVC-GeneBridge-weekly-strategy]]"
latest_nih_review: "[[02_Projects/AIVC/reviews/2026-11-22-NIA-K99-study-section-review]]"
latest_literature_radar: "[[02_Projects/AIVC/literature/2026-11-20-literature-radar]]"
---

# Weekly research strategy — AIVC / GeneBridge

## PI judgment

The priorities do not change merely because a new week started. Last week's three gates remain undocumented as complete: no aging/AD COMMIT/NO-GO artifact, no frozen all-fold GeneBridge disease-effect package, and no executed AIVC measured-target benchmark. The November 22 mock review is therefore **Overall Impact 8/9 — STAGNANT**. The November 20 literature raises the comparator bar—especially reliability-aware additive/residual decomposition, identifiable niche factors, registration controls, and paired longitudinal supervision—but contributes no applicant-generated evidence. This week must convert planning into one irreversible scope decision and one auditable result package; architecture work remains blocked.

## #1 MUST DO — Close the NIA premise-and-access gate

**SCIENTIFIC QUESTION**  
Is there one accessible aging/AD-relevant human neural or glial system in which a defined context or exposure modifies response to a bounded perturbation, with sufficient independent biological-unit support and a credible validation route?

**WHY NOW**  
This is the fatal K99 feasibility gap and has remained open across multiple weekly plans. Another aims draft, architecture diagram, or literature search cannot repair it. A documented NO-GO is scientifically and strategically better than continuing an unfounded NIA framing. This audit evaluates a K99 branch; it must not silently replace the canonical SCZ-centered AIVC program.

**HYPOTHESIS**  
At least one of no more than three candidate systems has matched perturbation/control observations across an aging/AD context or exposure, usable dose and time information, independent biological replication, a prespecified molecular endpoint, and a feasible controlled or external validation route.

**EXPERIMENT**  
Time-box the audit to two working days. For at most three candidate systems, verify accession or written access; population; aging/AD mechanism; context/exposure; perturbation and matched control; dose; time; donor/animal/culture/clone identifiers; assignment unit; batch/platform; molecular and functional endpoints; raw/count availability; and validation access. Build a context × perturbation × biological-unit support table and design matrix. Select exactly one system and estimand or issue NO-GO. Do not download full matrices before metadata and access pass.

**DATA REQUIRED**  
Sample-level metadata; assignment-unit identifiers; context/exposure, perturbation, control, population, dose, time, batch, and platform fields; endpoint definitions; raw/count access evidence; and written evidence for an independent dataset or feasible prospective assay. GeneBridge SCZ tissue is preparation evidence, not aging/AD perturbation evidence.

**MODEL / METHOD**  
Metadata/access audit; support-table construction; design-rank, overlap, aliasing, and weight-concentration checks; precision assessment at the true assignment unit; deployment-input declaration; and grouped-split plan. If a repeated-measures system passes, prespecify a context-by-perturbation interaction with an assay-appropriate likelihood and biological-unit random effects. Full rank is necessary but not sufficient for identification or precision.

**BASELINE**  
Gate baseline: no eligible NIA system. If one passes, preregister no-change/control mean, shared perturbation mean, nearest-context transfer, and additive ridge without an interaction before any graph, transformer, or generative model.

**METRIC**  
Primary: binary eligibility for estimating a context × perturbation response with matched controls, independent biological replication, practical overlap, protected testing, and a named validation route. Secondary: biological units per stratum, missing-control rate, context–cohort/platform aliasing, support concentration, projected interval width, and molecular/functional endpoint compatibility.

**SUCCESS CRITERION**  
By the end of working day two, save `02_Projects/AIVC/aging_AD_AIVC_premise_v1.md` ending in explicit **COMMIT** or **NO-GO**. COMMIT requires exactly one frozen population, context/exposure, perturbation class, dose/time, estimand, support table, confounding/overlap audit, grouped split plan, molecular and functional endpoints, baseline panel, precision rule, and named validation route. A documented NO-GO plus the minimum collaborator-generated pilot needed to reopen the gate also counts as completion.

**FAILURE INTERPRETATION**  
If no candidate passes, the available evidence cannot support the current NIA response-modeling premise. Do not pool incompatible cohorts, relabel observational tissue as intervention evidence, or broaden the architecture. Failure to issue either COMMIT or NO-GO within the time box is an execution failure, not unresolved science.

**EXPECTED OUTPUT**  
One signed-off premise artifact containing COMMIT or NO-GO and either an executable benchmark contract or a precise minimum-data/access request.

**COMPLEXITY:** MEDIUM  
**K99 VALUE:** 10/10  
**PUBLICATION VALUE:** 6/10

## #2 SHOULD DO — Freeze and execute the GeneBridge disease-effect preservation benchmark

**SCIENTIFIC QUESTION**  
When measured Xenium genes are masked and imputed, does the final GeneBridge method preserve donor-level SCZ diagnosis-effect direction and magnitude across cortical layers better than simple and nonspatial baselines without generating spurious disease associations?

**WHY NOW**  
GeneBridge is the nearest publication and strongest current evidence of independent computational work. Yet its DE counts, method ranking, donor inventory, folds, paths, and outputs remain historical or marked `VERIFY`. Reconstruction accuracy alone cannot support disease-discovery claims. This package is also the prerequisite for the AIVC context pilot.

**HYPOTHESIS**  
Across every eligible held-out Xenium gene in all three frozen folds and the same donor × layer units, the final verified GeneBridge method preserves measured SCZ coefficients better than the strongest simple/nonspatial comparator while retaining calibrated donor-level null behavior.

**EXPERIMENT**  
Freeze prediction paths and checksums, software/model versions, actual method panel, all three fold manifests, complete 24-donor reference inventory, 23-donor analysis cohort, Br6432 exclusion, and every other exclusion. Aggregate measured and imputed expression to identical donor × layer units. Freeze one transformation, eligible-gene universe, diagnosis contrast, covariates, repeated-donor method, and multiplicity family after rank/confounding checks. Fit the identical model to measured data and every verified method. Bootstrap donors for uncertainty and use covariate-aware donor-level diagnosis resampling for null calibration; repeat any outcome-based gene selection inside each resample.

**DATA REQUIRED**  
Measured 300-gene Xenium data; predictions for every verified method; three fold manifests; complete donor and exclusion metadata; diagnosis, age, sex, layer, run/slide, and QC fields; software/model versions; logs; checksums; and a separately harmonized reference-paper gene universe.

**MODEL / METHOD**  
Use one estimable repeated-donor model, provisionally `expression ~ Dx + scale(Age) + Sex + layer + (1 | donor)`, with an outcome distribution appropriate to the frozen transformed pseudobulk values. Add run or slide only if prespecified, identifiable, and full-rank; do not add both by habit. Perform donor bootstrap and covariate-aware donor-level null resampling, never treating cells or donor × layer rows as independent donors.

**BASELINE**  
Measured held-out genes are ground truth. Comparators: training-derived layer-specific gene mean, one verified nonspatial imputation baseline, SpaGE if present in current outputs, and every method actually represented in the frozen panel. Do not assume the remembered six-method panel or ENVI's historical lead.

**METRIC**  
Primary: Spearman correlation between measured and imputed SCZ diagnosis coefficients across the complete eligible held-out-gene universe. Secondary: sign concordance, coefficient RMSE, calibration slope/intercept, donor-bootstrap intervals, fold stability, discovery overlap under frozen thresholds, and diagnosis-resampling false-positive/discovery behavior.

**SUCCESS CRITERION**  
Deliver the all-fold, all-method package regardless of outcome. Claim disease-effect preservation only if the final method exceeds the strongest simple/nonspatial baseline on the primary metric, the donor-bootstrap 95% interval for that improvement is above zero, concordance is positive without material systematic calibration bias, and null resampling shows no excess discoveries at the declared threshold. Report every method, fold, and eligible gene.

**FAILURE INTERPRETATION**  
Good reconstruction with weak, unstable, or biased diagnosis-effect concordance means imputed genes should not support SCZ discovery claims. A changed winner or inconsistent donor/fold inventory indicates pipeline-version instability and blocks manuscript figures. A complete negative benchmark can still support a measurement-validity paper if the design and null controls are sound.

**EXPECTED OUTPUT**  
Verified method/version/checksum table; donor/exclusion/fold manifest; frozen analysis specification; measured-versus-imputed coefficient figure and table; donor-bootstrap and null-calibration report; manuscript-ready conclusion; and evidence-backed update to [[02_Projects/GeneBridge/experiments-and-results]].

**COMPLEXITY:** MEDIUM  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 10/10

## #3 OPTIONAL — Run the first measured-target spatial-context value test

**SCIENTIFIC QUESTION**  
Does local multicellular context improve prediction of measured held-out Xenium targets in unseen donors beyond intrinsic identity, design covariates, target-independent assay nuisance, and simple pooled context summaries?

**WHY NOW**  
AIVC still has no executed benchmark, while recent work further weakens architecture-only novelty. The first result must establish whether spatial context contains donor-transportable measured-target information at all. Start only after Priority #2 freezes the donor, exclusion, method, and gene-fold manifests.

**HYPOTHESIS**  
Cell-type-stratified local measured-expression summaries contain reproducible target information beyond intrinsic state and target-independent nuisance; their protected-test gain exceeds pooled/multiscale baselines and support-matched shuffle nulls and is not driven by one donor, layer, density regime, or technical field.

**EXPERIMENT**  
Split donors before normalization, feature construction, nuisance estimation, feature selection, or tuning. Use measured Xenium inputs and measured targets only, excluding the focal cell from all neighborhood summaries. Freeze nuisance variables, radii, cell-type strata, minimum-neighbor rules, and one pathway/module endpoint without protected-test outcomes. Under identical nested donor-grouped folds and tuning budgets, compare identity/design only, identity/design plus nuisance, pooled fixed-radius context, simple multiscale context, and cell-type-stratified context. Run within-stratum shuffles and support-matched replacements on the frozen model. Fit a small residual MLP only if the stratified linear model first beats every simpler comparator.

**DATA REQUIRED**  
Measured Xenium expression and coordinates; cell type and layer; donor, run, slide, density, morphology/QC metadata; locked exclusions and gene folds; target-independent nuisance definitions; and pathway/module definitions frozen without final-test information.

**MODEL / METHOD**  
Regularized multi-output regression with nested donor-grouped tuning: `M0 = identity + design`, `MQ = M0 + target-independent nuisance`, and `MQE = MQ + context`. Evaluate paired donor-level loss reduction. Treat nuisance adjustment as sensitivity analysis, not causal identification; replacement tests measure predictive reliance under a specified replacement distribution, not biological mechanism.

**BASELINE**  
Training-fold global mean; cell-type/layer mean; M0; MQ; MQ plus unstratified pooled context; and MQ plus fixed multiscale context. Exclude GNNs, transformers, conditional VAEs, dynamic GRNs, foundation-model branches, perturbation embeddings, and attribution modules from this pilot.

**METRIC**  
Primary: donor-averaged protected-test loss and paired donor-level loss reduction for cell-type-stratified MQE versus the strongest eligible baseline. Secondary: per-gene Spearman correlation and RMSE, calibration, donor/layer stability, empirical shuffle-null percentile, technical-field alignment, radius/density sensitivity, and replacement response.

**SUCCESS CRITERION**  
Advance richer context modeling only if stratified context improves over the strongest nuisance-aware simple baseline, the donor-bootstrap 95% interval for paired improvement excludes zero and exceeds a practical threshold frozen from control/replicate variability before final testing, the gain exceeds the 95th percentile of the support-matched shuffle null, and no single donor, layer, density regime, or technical field explains it. Retain the MLP only if it adds protected-test value over the linear context model.

**FAILURE INTERPRETATION**  
A precise null with functioning controls argues against the selected targets/scales as an AIVC context benchmark. Gains reproduced by shuffles or technical fields indicate leakage, assay structure, or proxy use. A gain confined to one donor or layer indicates poor transport. Failed controls make the result inconclusive. None of these outcomes establishes or refutes perturbation causality.

**EXPECTED OUTPUT**  
Versioned data contract and experiment-registry entry; locked manifests; leakage/nuisance audit; all baseline predictions; donor-level paired-loss and shuffle-null figures; subgroup-stability table; update to [[02_Projects/AIVC/experiments-and-results]]; and an explicit advance/stop/inconclusive decision.

**COMPLEXITY:** MEDIUM  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 9/10

## STOP / deprioritize

**Stop architecture expansion and broad literature accumulation this week.** Do not implement a GNN, graph transformer, dynamic GRN, SpaAxFormer-like transformer, conditional VAE, flow-matching branch, foundation-model interface, or attribution module. These activities have low immediate scientific value because they do not resolve NIA feasibility, validate the GeneBridge disease claim, or demonstrate that spatial context adds measured-target information. Resume architecture comparisons only after Priority #3 produces a leakage-resistant positive gap.

## Evidence used

- [[02_Projects/AIVC/current-state]]
- [[02_Projects/AIVC/experiments-and-results]]
- [[02_Projects/AIVC/todo-and-next-actions]]
- [[02_Projects/AIVC/literature/2026-11-20-literature-radar]]
- [[02_Projects/AIVC/reviews/2026-11-22-NIA-K99-study-section-review]]
- [[02_Projects/GeneBridge/current-state]]
- [[02_Projects/GeneBridge/experiments-and-results]]
- [[02_Projects/GeneBridge/todo-and-next-actions]]
- [[09_Planning/active-tasks]]
- [[09_Planning/unanswered-questions]]
- [[09_Planning/weekly-strategies/2026-11-16-AIVC-GeneBridge-weekly-strategy]]
