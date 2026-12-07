---
type: weekly-research-strategy
projects: [AIVC, GeneBridge]
week_of: 2026-11-30
status: active
created: 2026-11-30
last_updated: 2026-11-30
confidence: medium
previous_strategy: "[[09_Planning/weekly-strategies/2026-11-23-AIVC-GeneBridge-weekly-strategy]]"
latest_nih_review: "[[02_Projects/AIVC/reviews/2026-11-29-NIA-K99-study-section-review]]"
latest_literature_radar: "[[02_Projects/AIVC/literature/2026-11-27-literature-radar]]"
---

# Weekly research strategy — AIVC / GeneBridge

## PI judgment

No evidence gate from last week is documented as closed. AIVC still has no finalized benchmark; GeneBridge's all-fold evidence package, method ranking, and historical DE numbers remain unverified; and the NIA aging/AD branch still lacks a COMMIT/NO-GO premise-and-access artifact. The November 29 mock review therefore remains **Overall Impact 8/9 — STAGNANT**. Recent literature raises the control standard—count/depth shortcut audits, multimodal-discordance preservation, composition-versus-state separation, representation audits, and process-level graph nulls—but supplies no applicant-generated evidence. The order should not change: close the premise gate, freeze the nearest publishable evidence, then run one measured-target context test.

## #1 MUST DO — Issue the NIA aging/AD premise-and-access COMMIT/NO-GO

**SCIENTIFIC QUESTION**  
Is there one accessible aging/AD-relevant human neural or glial system in which a defined context or exposure modifies response to a bounded perturbation, with enough independent biological-unit support and an executable molecular-plus-functional validation route?

**WHY NOW**  
This is the fatal feasibility gap in the K99 concept and has remained open for multiple weeks. More architecture, literature, or aims prose cannot repair it. A documented NO-GO is more valuable than continuing an unsupported NIA framing, and this branch must not silently replace the canonical SCZ-centered AIVC program.

**HYPOTHESIS**  
At least one of no more than three candidate systems has matched perturbation/control observations across a defined aging/AD context, usable dose/time information, independent biological replication, estimable context-by-perturbation support, a prespecified molecular endpoint, and a feasible controlled or orthogonal functional validation route.

**EXPERIMENT**  
Time-box a metadata/access audit to the first two working days. For at most three candidate systems, verify accession or written access; population; aging/AD mechanism; context/exposure; perturbation and matched control; dose; time; biological assignment unit; batch/platform; molecular and functional endpoints; count/raw-data availability; and validation access. Build a context × perturbation × biological-unit support table and design matrix. Select exactly one system and estimand or issue NO-GO. Do not download full matrices before metadata and access pass.

**DATA REQUIRED**  
Sample-level metadata containing context/exposure, perturbation, control, population, dose, time, donor/animal/culture/clone or perturbation-batch identifiers, batch/platform, molecular endpoint, functional endpoint, and access status; plus written evidence for an independent dataset or prospective assay route. GeneBridge SCZ tissue is preparation evidence, not aging/AD perturbation evidence.

**MODEL / METHOD**  
Metadata/access audit; support-table construction; design-rank, overlap, aliasing, and weight-concentration checks; precision assessment at the true assignment unit; deployment-input declaration; and grouped-split plan. If a repeated-measures system passes, prespecify `response ~ context * perturbation + dose + time + batch + (1 | biological_unit)` with an assay-appropriate likelihood. Full rank is necessary but not sufficient for identification or precision.

**BASELINE**  
Gate baseline: no eligible NIA system. If one passes, preregister no-change/control mean, shared perturbation mean, nearest-context transfer, and additive ridge without an interaction before any graph, transformer, or generative model.

**METRIC**  
Primary: binary eligibility for estimating a context × perturbation response with matched controls, independent biological replication, practical overlap, protected testing, and a named validation route. Secondary: biological units per stratum, missing-control rate, context–cohort/platform aliasing, support concentration, projected interval width, and endpoint compatibility.

**SUCCESS CRITERION**  
Save `02_Projects/AIVC/aging_AD_AIVC_premise_v1.md` within two working days, ending in explicit **COMMIT** or **NO-GO**. COMMIT requires exactly one frozen population, context/exposure, perturbation class, dose/time, estimand, support table, confounding/overlap audit, grouped split plan, molecular and functional endpoints, baseline panel, precision rule, and named validation route. A documented NO-GO plus the minimum collaborator-generated pilot needed to reopen the gate also counts as success.

**FAILURE INTERPRETATION**  
If no candidate passes, current evidence cannot support the NIA response-modeling premise. Do not pool incompatible cohorts or relabel observational tissue as intervention evidence. Failure to issue either COMMIT or NO-GO within the time box is execution failure, not unresolved science.

**EXPECTED OUTPUT**  
One signed-off premise artifact containing COMMIT or NO-GO and either an executable benchmark contract or a precise minimum-data/access request.

**COMPLEXITY:** MEDIUM  
**K99 VALUE:** 10/10  
**PUBLICATION VALUE:** 6/10

## #2 SHOULD DO — Freeze and execute the GeneBridge disease-effect preservation benchmark

**SCIENTIFIC QUESTION**  
When measured Xenium genes are masked and imputed, does the final GeneBridge method preserve donor-level SCZ diagnosis-effect direction and magnitude across cortical layers better than simple and nonspatial baselines without creating spurious disease associations?

**WHY NOW**  
GeneBridge is the nearest publication and strongest current evidence of independent computational work, yet its method panel, ENVI lead, donor inventory, folds, paths, and DE summaries remain historical or marked `VERIFY`. Reconstruction accuracy alone cannot justify disease-discovery claims. Its frozen manifests are also prerequisites for the AIVC context pilot.

**HYPOTHESIS**  
Across every eligible held-out Xenium gene in all three frozen folds and identical donor × layer units, the final verified method preserves measured SCZ coefficients better than the strongest simple/nonspatial comparator while retaining calibrated donor-level null behavior.

**EXPERIMENT**  
Freeze prediction paths and checksums, model/software versions, actual method panel, all three fold manifests, complete 24-donor reference inventory, 23-donor analysis cohort, Br6432 exclusion, and every other exclusion. Aggregate measured and imputed expression to identical donor × layer units. Freeze the transformation, eligible-gene universe, diagnosis contrast, covariates, repeated-donor method, and multiplicity family after rank/confounding checks. Fit the identical model to measured data and every verified method. Bootstrap donors for uncertainty and use covariate-aware donor-level diagnosis resampling for null calibration; repeat outcome-based gene selection inside each resample.

**DATA REQUIRED**  
Measured 300-gene Xenium data; predictions for every verified method; three gene-fold manifests; complete donor/exclusion metadata; diagnosis, age, sex, layer, run/slide, and QC fields; software/model versions; logs; checksums; and a separately harmonized reference-paper gene universe.

**MODEL / METHOD**  
Use one estimable repeated-donor model, provisionally `expression ~ Dx + scale(Age) + Sex + layer + (1 | donor)`, with a likelihood appropriate to the frozen transformed pseudobulk values. Add run or slide only if prespecified, identifiable, and full-rank; do not add both by habit. Use donor bootstrap and covariate-aware donor-level null resampling, never cells or donor × layer rows as independent donors.

**BASELINE**  
Measured held-out genes are ground truth. Comparators: training-derived layer-specific gene mean, one verified nonspatial imputation method, SpaGE if present in current outputs, and every method actually represented in the frozen panel. Do not assume either the remembered six-method panel or ENVI's historical lead.

**METRIC**  
Primary: Spearman correlation between measured and imputed SCZ diagnosis coefficients across the complete eligible held-out-gene universe. Secondary: sign concordance, coefficient RMSE, calibration slope/intercept, donor-bootstrap intervals, fold stability, discovery overlap under frozen thresholds, and diagnosis-resampling false-positive/discovery behavior.

**SUCCESS CRITERION**  
Deliver the complete all-fold, all-method package regardless of outcome. Claim disease-effect preservation only if the final method beats the strongest simple/nonspatial baseline on the primary metric, the donor-bootstrap 95% interval for improvement is above zero, concordance is positive without material systematic calibration bias, and null resampling shows no excess discoveries at the declared threshold. Report every eligible gene, fold, and method.

**FAILURE INTERPRETATION**  
Good reconstruction with weak, unstable, or biased diagnosis-effect concordance means imputed genes should not support SCZ discovery claims. A changed winner or inconsistent donor/fold inventory indicates pipeline-version instability and blocks manuscript figures. A complete negative benchmark can still support a measurement-validity paper if the design and null controls are sound.

**EXPECTED OUTPUT**  
Verified method/version/checksum table; donor/exclusion/fold manifest; frozen analysis specification; measured-versus-imputed coefficient figure and table; donor-bootstrap and null-calibration report; manuscript-ready conclusion; and evidence-backed update to [[02_Projects/GeneBridge/experiments-and-results]].

**COMPLEXITY:** HIGH  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 10/10

## #3 OPTIONAL — Run the first measured-target spatial-context value test

**SCIENTIFIC QUESTION**  
Does local multicellular context improve prediction of measured held-out Xenium targets in unseen donors beyond intrinsic identity, design covariates, target-independent assay nuisance, and simple pooled context summaries?

**WHY NOW**  
AIVC still has no executed benchmark, while the comparator field further weakens architecture-only novelty. The first result must establish whether spatial context contains donor-transportable measured-target information at all. Start only after Priority #2 freezes donor, exclusion, and gene-fold manifests.

**HYPOTHESIS**  
Cell-type-stratified local measured-expression summaries contain reproducible target information beyond intrinsic state, composition, and target-independent nuisance; their protected-test gain exceeds pooled/multiscale baselines and support-matched shuffle nulls and is not explained by one donor, layer, density regime, depth/detection pattern, or technical field.

**EXPERIMENT**  
Split donors before normalization, feature construction, nuisance estimation, feature selection, or tuning. Use measured Xenium inputs and measured targets only, excluding the focal cell from all neighborhood summaries. Freeze nuisance variables, radii, cell-type strata, minimum-neighbor rules, and one pathway/module endpoint without protected-test outcomes. Under identical nested donor-grouped folds and tuning budgets, compare identity/design only, identity/design plus nuisance, pooled fixed-radius context, simple multiscale context, and cell-type-stratified context. Run within-stratum shuffles and support-matched replacements. Add a count/value audit using depth, detection, rank, count thinning, and target-independent scalar controls. Fit a small residual MLP only if stratified linear context first beats every simpler comparator.

**DATA REQUIRED**  
Measured Xenium expression and coordinates; cell type, layer, donor, run, slide, density, morphology, depth/detection, segmentation, and QC metadata; locked exclusions and gene folds; target-independent nuisance definitions; and pathway/module definitions frozen without final-test information.

**MODEL / METHOD**  
Regularized multi-output regression with nested donor-grouped tuning: `M0 = identity + design`, `MQ = M0 + target-independent nuisance`, and `MQE = MQ + context`. Evaluate paired donor-level loss reduction. Separate composition-only from within-cell-type-state context. Treat nuisance adjustment as sensitivity analysis, not causal identification; replacement tests measure predictive reliance under a specified replacement distribution, not mechanism.

**BASELINE**  
Training-fold global mean; cell-type/layer mean; M0; MQ; MQ plus unstratified pooled context; MQ plus fixed multiscale context; depth/detection scalar controls; and support-matched shuffled context. Exclude GNNs, transformers, conditional VAEs, dynamic GRNs, foundation-model branches, and attribution modules from this pilot.

**METRIC**  
Primary: donor-averaged protected-test loss and paired donor-level loss reduction for cell-type-stratified MQE versus the strongest eligible baseline. Secondary: per-gene Spearman correlation and RMSE, calibration, donor/layer stability, empirical shuffle-null percentile, technical-field alignment, radius/density sensitivity, composition-versus-state contribution, and count/depth sensitivity.

**SUCCESS CRITERION**  
Advance richer context modeling only if stratified context improves over the strongest nuisance-aware simple baseline, the donor-bootstrap 95% interval for paired improvement excludes zero and exceeds a practical threshold frozen from control/replicate variability before final testing, the gain exceeds the 95th percentile of the support-matched shuffle null, and no single donor, layer, density regime, depth/detection pattern, or technical field explains it. Retain the MLP only if it adds protected-test value over the linear context model.

**FAILURE INTERPRETATION**  
A precise null with functioning controls argues against the selected targets/scales as an AIVC context benchmark. Gains reproduced by shuffles, count/depth controls, composition alone, or technical fields indicate leakage, assay structure, or proxy use. A gain confined to one donor or layer indicates poor transport. Failed controls make the result inconclusive. None of these outcomes establishes or refutes perturbation causality.

**EXPECTED OUTPUT**  
Versioned data contract and experiment-registry entry; locked manifests; leakage/nuisance/count audit; all baseline predictions; donor-level paired-loss and shuffle-null figures; subgroup-stability table; update to [[02_Projects/AIVC/experiments-and-results]]; and an explicit advance/stop/inconclusive decision.

**COMPLEXITY:** HIGH  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 9/10

## STOP / deprioritize

**Stop architecture expansion and broad literature accumulation this week.** Do not implement a GNN, graph transformer, dynamic GRN, process-level graph, conditional VAE, flow-matching branch, foundation-model interface, or attribution module. These activities have low immediate scientific value because they do not resolve NIA feasibility, validate the GeneBridge disease claim, or demonstrate that spatial context adds measured-target information. Resume architecture comparisons only after Priority #3 produces a leakage-resistant positive gap.

## Evidence used

- [[02_Projects/AIVC/current-state]]
- [[02_Projects/AIVC/experiments-and-results]]
- [[02_Projects/AIVC/todo-and-next-actions]]
- [[02_Projects/AIVC/literature/2026-11-27-literature-radar]]
- [[02_Projects/AIVC/reviews/2026-11-29-NIA-K99-study-section-review]]
- [[02_Projects/GeneBridge/current-state]]
- [[02_Projects/GeneBridge/experiments-and-results]]
- [[02_Projects/GeneBridge/todo-and-next-actions]]
- [[09_Planning/active-tasks]]
- [[09_Planning/unanswered-questions]]
- [[09_Planning/weekly-strategies/2026-11-23-AIVC-GeneBridge-weekly-strategy]]
