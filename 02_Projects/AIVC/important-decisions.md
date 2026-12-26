---
type: decisions
project: "AIVC"
status: planning
last_updated: 2026-12-26
confidence: medium
---

# AIVC — Important Decisions

- ✅ Learn GNN/transformer foundations deeply enough to implement, not only use wrappers.
- ✅ Compare explicit graphs with pure-transformer alternatives.
- ✅ Judge architecture on perturbation-response generalization, not reconstruction alone.
- ✅ Make biological graph assumptions explicit and testable.
- ✅ Freeze the biological question, population-level estimand, datasets, held-out splits, baselines, and go/no-go rule before developing another architecture.
- ✅ Treat graph-versus-transformer choices as implementation questions, not as the scientific premise or NIH-level innovation.
- ✅ Do not relabel SCZ work as aging research; an NIA framing requires a selected aging/AD system and direct premise evidence.
- ✅ Keep execution ordered as: aging/AD premise-and-access **COMMIT/NO-GO**, GeneBridge evidence freeze, then a bounded SCZ context-value pilot; do not expand architectures before these gates.
- ✅ Require a strong simple/reliability-aware baseline, delta/effect-space metrics, support-distance reporting, and donor/target-family holdouts before treating graph or transformer complexity as useful.
- ✅ Add donor/context-aware low-rank transfer and measured-single-plus-interaction-residual baselines before any complex perturbation architecture claim.
- ✅ Treat spatial, regulatory, and process-level graph edges as uncertain hypotheses; require null graphs and held-out intervention or orthogonal validation before causal or mechanistic language.
- ✅ Preserve multimodal discordance and separate composition from within-cell-type state; audit depth/count shortcuts and rare-state representation before scaling foundation-model inputs.

## December 2026 literature-derived controls

- ✅ Calibrate sampling effects, including cells-per-perturbation, before comparing perturbation models; keep heterogeneity/abundance separate from calibrated effect magnitude.
- ✅ Treat perturbation outcomes as population/set-level observations rather than fictitious paired cells; require set/distribution metrics alongside effect direction and magnitude.
- ✅ Compare gene, program, and hierarchical tokenizers under matched budgets and donor/target holdouts; program-token evidence remains author-reported and mostly K562-based.
- ✅ Add functional endpoints beyond RNA when data and validation access exist; T-cell functional-prediction results do not establish neural/SCZ transfer.
- ✅ Use state-specific, soft graph priors that can combine sequence, RNA–ATAC, and perturbational evidence; no causal or mechanistic claim without intervention or orthogonal validation.
- ✅ Require compact/simple transfer and measured-single-plus-residual baselines, plus direct CARD-style flow comparison, before architecture expansion.
- ✅ Keep semantic knowledge priors inspectable and upstream of numerical prediction; isolate language models from outcomes and ablate evidence fields before claiming value.
- ✅ Separate shared response from context-specific residuals and require donor × cell-type × perturbation holdouts for both components.
- ✅ Keep donor/disease/cell-state context persistent through model branches; compare simple context modulation and late fusion before context-conditioned graph complexity.
- ✅ Require count-aware CAR or distance-only spatial baselines, blocked-region/donor holdouts, and calibrated uncertainty before claiming morphology-aware graph value.
- ✅ Treat abstention and measurement acquisition as explicit outputs alongside prediction; prediction outside supported conditions must not be forced.

## December 21–23 literature-derived controls

- ✅ Make calibrated program/shrinkage prediction and same-target retrieval baselines mandatory before claiming graph-transformer value; test residual gains under donor × cell-type × perturbation holdouts.
- ✅ Add a disease-design validity gate: inspect source–diagnosis connectivity and effective donor support (`neff`), include healthy-versus-healthy sham contrasts, and reject models that align more with study bank than within-bank disease effects.
- ✅ Treat sequence/regulatory and ligand–receptor/TF–target edges as confidence-weighted priors, not fixed truth; require leave-one-prior-out, null, graph-distance, and perturbational or orthogonal checks.
- ✅ Keep measured and imputed spatial expression provenance separate and require pathway, rare-state, neighborhood, and uncertainty/abstention checks before using imputed genes as AIVC evidence.
