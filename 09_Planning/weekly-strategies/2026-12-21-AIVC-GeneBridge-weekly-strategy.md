---
type: weekly-research-strategy
projects: [AIVC, GeneBridge]
week_of: 2026-12-21
status: active
created: 2026-12-21
last_updated: 2026-12-21
confidence: medium
previous_strategy: "[[09_Planning/weekly-strategies/2026-12-14-AIVC-GeneBridge-weekly-strategy]]"
latest_nih_review: "[[02_Projects/AIVC/reviews/2026-12-20-NIA-K99-study-section-review]]"
latest_literature_radar: "[[02_Projects/AIVC/literature/2026-12-18-literature-radar]]"
---

# Weekly research strategy — AIVC / GeneBridge

## PI judgment

The same three gates remain open: no aging/AD COMMIT/NO-GO, no frozen all-fold GeneBridge disease-effect package, and no executed AIVC benchmark. The December 20 mock NIA review remains **Overall Impact 8/9 — STAGNANT**, and the December 18 literature further weakens architecture-only novelty. This week is not for more design. Close the NIA gate in a four-hour decision block, then put the main labor into the nearest manuscript-grade result. The context pilot starts only from frozen GeneBridge manifests.

## #1 MUST DO — Issue the NIA aging/AD COMMIT/NO-GO decision

**SCIENTIFIC QUESTION**  
Does the documented evidence identify one accessible aging/AD-relevant neural or glial system in which a defined context modifies a bounded perturbation response across independent biological units, with molecular and functional endpoints and an executable validation route?

**WHY NOW**  
This unresolved gate is the fatal K99 weakness and has survived repeated weekly deadlines. The current vault contains no qualifying system or access commitment. Another open-ended search would consume time without adding preliminary data; an explicit NO-GO is scientifically and strategically better than unsupported NIA framing and protects the canonical SCZ program from silent relabeling.

**HYPOTHESIS**  
The currently documented systems will not satisfy all eligibility requirements; therefore the defensible decision is **NO-GO** unless existing, verifiable metadata and written access evidence demonstrate one complete context × perturbation design during the time box.

**EXPERIMENT**  
Use one four-hour block. Audit at most three already identified candidate systems—do not launch a new broad search. For each, complete a single row covering population, aging/AD mechanism, context/exposure, perturbation/control, dose/time, true assignment unit, independent biological replication, molecular endpoint, functional endpoint, raw/count access, protected test, and validation access. End the artifact with COMMIT only if every mandatory field is evidenced; otherwise issue NO-GO and specify the minimum collaborator-generated pilot needed to reopen the branch.

**DATA REQUIRED**  
Sample-level metadata or a citable data dictionary; accession or written access evidence; donor/animal/culture/clone or perturbation-batch IDs; context, perturbation, control, dose, time, batch, and platform; measured molecular and functional endpoints; raw/count availability; and written evidence for an independent dataset or prospective assay. GeneBridge SCZ tissue does not qualify as aging/AD perturbation evidence.

**MODEL / METHOD**  
Metadata/access audit; context × perturbation × biological-unit support table; design-rank, aliasing, overlap, and precision check; deployment-input declaration; grouped-split plan; binary evidence gate. No predictive architecture is needed.

**BASELINE**  
The null/default is **no eligible NIA response system**. COMMIT must beat this baseline with evidence for every mandatory design and access field, not plausibility or literature precedent.

**METRIC**  
Primary: complete versus incomplete eligibility across all mandatory fields. Secondary: independent units per stratum, missing-control rate, context–cohort/platform aliasing, support concentration, projected interval width, and presence of a named executable validation route.

**SUCCESS CRITERION**  
Create `02_Projects/AIVC/aging_AD_AIVC_premise_v1.md` within four hours and end with explicit **COMMIT** or **NO-GO**. COMMIT requires exactly one population, context, perturbation class, dose/time, estimand, support table, overlap/confounding audit, grouped split, molecular endpoint, functional endpoint, protected test, baseline panel, precision rule, and named validation route. If any mandatory element lacks evidence, issue NO-GO; that still counts as successful closure.

**FAILURE INTERPRETATION**  
NO-GO means the present NIA formulation lacks an executable response system; it does not refute the general AIVC idea or SCZ program. Failing to make either decision inside the time box is execution failure, not scientific uncertainty.

**EXPECTED OUTPUT**  
One signed-off premise artifact containing COMMIT plus an executable data contract, or NO-GO plus the exact minimum data/access request needed to reopen the NIA branch.

**COMPLEXITY:** LOW  
**K99 VALUE:** 10/10  
**PUBLICATION VALUE:** 4/10

## #2 SHOULD DO — Freeze and execute the GeneBridge disease-effect preservation benchmark

**SCIENTIFIC QUESTION**  
When measured Xenium genes are masked and imputed, does the final GeneBridge method preserve donor-level SCZ diagnosis-effect direction and magnitude across cortical layers better than simple and nonspatial baselines without creating false disease associations?

**WHY NOW**  
GeneBridge is the nearest strong publication and the clearest candidate-owned computational evidence for future grants and faculty applications. Yet the remembered ENVI lead, six-method panel, donor list, three folds, paths, and DE summaries remain historical or marked `VERIFY`. Reconstruction metrics cannot justify downstream disease-discovery claims; this benchmark determines what the paper can honestly claim.

**HYPOTHESIS**  
Across every eligible held-out Xenium gene in all three frozen folds and identical donor × layer units, the final verified method preserves measured SCZ coefficients better than the strongest simple/nonspatial comparator, with a donor-bootstrap improvement above zero and calibrated donor-level null behavior.

**EXPERIMENT**  
Recover and checksum canonical current outputs. Freeze the actual method/version table, 24-donor reference inventory, 23-donor analysis cohort, Br6432 exclusion, all other exclusions, three gene-fold manifests, prediction paths, transformation, eligible-gene universe, diagnosis contrast, covariates, repeated-donor handling, and multiplicity family. Aggregate measured and imputed values to identical donor × layer units. Fit the same diagnosis model to measured data and every verified method. Bootstrap donors for uncertainty and perform covariate-aware donor-level diagnosis resampling for null calibration; repeat any outcome-based gene selection inside each resample. Report every method, fold, and eligible gene regardless of outcome.

**DATA REQUIRED**  
Measured 300-gene Xenium matrix; predictions from every method present in canonical outputs; three fold manifests; complete donor/exclusion metadata; diagnosis, age, sex, layer, run/slide, cell-count, and QC fields; software/model versions, logs, paths, and checksums; separately harmonized gene universe for comparison with bioRxiv DOI `10.64898/2026.02.16.706214`.

**MODEL / METHOD**  
One frozen estimable repeated-donor model, provisionally `expression ~ Dx + scale(Age) + Sex + layer + (1 | donor)`, using a likelihood appropriate to the frozen pseudobulk transformation. Add run or slide only if prespecified and full-rank; do not automatically include both. Use donor bootstrap and covariate-aware donor-level null resampling, never cells or donor × layer rows as independent donors.

**BASELINE**  
Measured held-out genes are ground truth. Comparators: training-derived layer-specific gene mean, additive/ridge imputation, the strongest verified nonspatial method, SpaGE if present, and every method actually represented in current outputs. Do not assume the remembered six-method panel or ENVI's lead.

**METRIC**  
Primary: Spearman correlation between measured and imputed SCZ diagnosis coefficients across the complete eligible held-out-gene universe. Secondary: sign concordance, coefficient RMSE, calibration slope/intercept, donor-bootstrap intervals, fold stability, discovery overlap under frozen thresholds, and diagnosis-resampling false-positive/discovery behavior.

**SUCCESS CRITERION**  
Deliver the complete all-fold, all-method package regardless of result. Claim disease-effect preservation only if the final method beats the strongest simple/nonspatial baseline on the primary metric, the donor-bootstrap 95% interval for improvement excludes zero, coefficient direction is positively concordant without material calibration bias, and null resampling shows no excess discoveries at the declared threshold.

**FAILURE INTERPRETATION**  
Good reconstruction with weak, unstable, or biased diagnosis-effect concordance means imputed genes cannot support SCZ discovery claims. A changed winner or inconsistent donor/fold inventory indicates pipeline-version instability and blocks manuscript figures. A complete negative result remains publishable as a rigorous boundary on disease inference after spatial imputation.

**EXPECTED OUTPUT**  
Verified method/version/checksum table; donor/exclusion/fold manifests; frozen statistical specification; all-fold measured-versus-imputed coefficient table and figure; donor-bootstrap and null-calibration report; manuscript-ready claim or limitation; evidence-backed update to [[02_Projects/GeneBridge/experiments-and-results]].

**COMPLEXITY:** HIGH  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 10/10

## #3 OPTIONAL — Run the bounded measured-target spatial-context value pilot

**SCIENTIFIC QUESTION**  
Does local multicellular context improve measured held-out Xenium-target prediction in unseen donors beyond intrinsic identity, design covariates, target-independent assay nuisance, ordinary spatial smoothing, and simple pooled-context summaries?

**WHY NOW**  
AIVC still has no executed benchmark. Recent literature shows that retrieval, quantitative encoding, shared effects, count/depth structure, and ordinary smoothing can masquerade as context or graph intelligence. This pilot tests whether there is a real donor-transportable context signal before any GNN, transformer, or conditional generative model is justified. It begins only after Priority #2 freezes donor, exclusion, and gene-fold manifests.

**HYPOTHESIS**  
Cell-type-stratified local measured-expression summaries provide reproducible target information beyond intrinsic state, composition, nuisance, and distance-only smoothing; protected-test gains exceed support-matched shuffle nulls and are not carried by one donor, layer, density regime, depth/detection pattern, or technical field.

**EXPERIMENT**  
Split donors before normalization, nuisance estimation, feature construction, feature selection, or tuning. Use measured Xenium inputs and targets only and exclude the focal cell from every neighborhood feature. Freeze radii, cell-type strata, minimum-neighbor rules, nuisance variables, and one pathway/module endpoint without protected-test outcomes. Under identical nested donor-grouped folds and budgets, compare identity/design, identity/design plus nuisance, distance-only or count-aware smoothing, pooled fixed-radius context, simple multiscale context, and cell-type-stratified context. Run within-stratum shuffles and support-matched replacements. Add depth, detection, rank, count-thinning, and target-independent scalar controls. Test a small residual MLP only if stratified linear context first beats all simpler comparators.

**DATA REQUIRED**  
Measured Xenium expression and coordinates; cell type, layer, donor, run, slide, density, morphology, depth/detection, segmentation, cell-count, and QC metadata; locked exclusions and gene folds; target-independent nuisance definitions; pathway/module definitions frozen without protected-test information.

**MODEL / METHOD**  
Regularized multi-output regression with nested donor-grouped tuning: `M0 = identity + design`, `MQ = M0 + target-independent nuisance`, and `MQE = MQ + context`. Evaluate paired donor-level loss reduction. Separate composition-only from within-cell-type-state context. Treat replacement as predictive-reliance evidence, not causal mechanism.

**BASELINE**  
Training-fold global mean; cell-type/layer mean; M0; MQ; distance-only or count-aware CAR-style smoothing; MQ plus pooled context; MQ plus fixed multiscale context; depth/detection controls; support-matched shuffled context. No GNN, transformer, conditional VAE, diffusion/flow, foundation-model, semantic-prior, or attribution branch.

**METRIC**  
Primary: donor-averaged protected-test loss and paired donor-level loss reduction for cell-type-stratified MQE versus the strongest eligible baseline. Secondary: per-gene Spearman correlation and RMSE, calibration, donor/layer stability, empirical shuffle-null percentile, technical-field alignment, radius/density sensitivity, composition-versus-state contribution, and count/depth sensitivity.

**SUCCESS CRITERION**  
Advance richer context modeling only if stratified context improves over the strongest nuisance- and smoothing-aware baseline, the donor-bootstrap 95% interval for paired improvement excludes zero and exceeds a practical threshold frozen before protected testing, the gain exceeds the 95th percentile of the support-matched shuffle null, and no single donor, layer, density regime, count/depth pattern, or technical field explains it. Retain the MLP only if it adds protected-test value over linear context.

**FAILURE INTERPRETATION**  
A precise null with functioning controls argues against these targets/scales as an AIVC context benchmark. Gains reproduced by smoothing, shuffles, composition alone, count/depth, or technical fields indicate proxy use or assay structure. A gain confined to one donor or layer lacks transport. Failed controls make the result inconclusive. None of these outcomes establishes or refutes perturbation causality.

**EXPECTED OUTPUT**  
Versioned data contract and experiment-registry entry; locked manifests; leakage/nuisance/count audit; all baseline predictions; donor-level paired-loss and shuffle-null figures; subgroup-stability table; update to [[02_Projects/AIVC/experiments-and-results]]; explicit **ADVANCE**, **STOP**, or **INCONCLUSIVE** decision.

**COMPLEXITY:** HIGH  
**K99 VALUE:** 8/10  
**PUBLICATION VALUE:** 9/10

## STOP / deprioritize

**Stop architecture expansion and broad literature accumulation this week.** Do not implement graph transformers, dynamic GRNs, conditional VAEs, diffusion/flow models, rank-token foundation-model branches, semantic-prior capsules, multimodal fusion, or attribution modules. Graph-plus-attention is already crowded, and none of these has scientific value until the premise decision is closed and simple leakage-resistant benchmarks demonstrate a real prediction gap.

## Evidence used

- [[02_Projects/AIVC/current-state]]
- [[02_Projects/AIVC/experiments-and-results]]
- [[02_Projects/AIVC/todo-and-next-actions]]
- [[02_Projects/AIVC/literature/2026-12-18-literature-radar]]
- [[02_Projects/AIVC/reviews/2026-12-20-NIA-K99-study-section-review]]
- [[02_Projects/GeneBridge/current-state]]
- [[02_Projects/GeneBridge/experiments-and-results]]
- [[02_Projects/GeneBridge/todo-and-next-actions]]
- [[09_Planning/active-tasks]]
- [[09_Planning/unanswered-questions]]
- [[09_Planning/weekly-strategies/2026-12-14-AIVC-GeneBridge-weekly-strategy]]
