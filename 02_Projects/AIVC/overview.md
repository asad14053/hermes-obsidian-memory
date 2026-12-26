---
type: project-overview
project: "AIVC"
status: active
last_updated: 2026-12-20
confidence: high
---

# AIVC — Overview

AIVC = AI Virtual Cell.

## Working concept

**User-supplied outline received September 23:** [[02_Projects/AIVC/project-outline|Project outline — original PDF and multimodal diagram]]. The core design separates cell identity and local microenvironment into a universal representation (UR), then uses a virtual instrument (VI) to predict cell-type-specific activity under altered environments. The accompanying diagram extends this to multimodal inputs, explicit gene perturbations, hierarchical neighborhood attention, and a conditional VAE. These are proposed designs, not completed results; the PDF and diagram are preserved as distinct specifications.

Earlier broad interests included a predictive cellular simulator integrating:
- gene expression,
- epigenetic state,
- protein interactions,
- spatial context,
- disease state,
- perturbations.

## Current phase

Learning/design rather than finalized training.

Main interests:
- GNNs,
- transformers,
- graph/transformer hybrids,
- causal perturbation models,
- graph construction/update,
- unseen-perturbation generalization.

## Project notes

- [[02_Projects/AIVC/project-outline|User-supplied project outline and preserved source files]]
- [[02_Projects/AIVC/current-state|Current state]]
- [[02_Projects/AIVC/goals|Goals]]
- [[02_Projects/AIVC/important-decisions|Important decisions]]
- [[02_Projects/AIVC/datasets|Datasets]]
- [[02_Projects/AIVC/methods|Methods]]
- [[02_Projects/AIVC/experiments-and-results|Experiments and results]]
- [[02_Projects/AIVC/environment-and-paths|Environment and paths]]
- [[02_Projects/AIVC/errors-and-fixes|Errors and fixes]]
- [[02_Projects/AIVC/todo-and-next-actions|TODO and next actions]]
- [[02_Projects/AIVC/literature/important-literature|Curated important literature]]
- [[02_Projects/AIVC/reviews/2026-12-20-NIA-K99-study-section-review|Latest NIA K99 study-section review — 2026-12-20 (8/9; stagnant relative to December 19; no material evidence change)]]
- [[02_Projects/AIVC/reviews/2026-12-19-NIA-K99-study-section-review|NIA K99 study-section review — 2026-12-19 (8/9; getting weaker; no project milestone closed while comparator and validation standards advanced)]]
- [[02_Projects/AIVC/reviews/2026-12-13-NIA-K99-study-section-review|NIA K99 study-section review — 2026-12-13 (8/9; stagnant; no material evidence change since December 12)]]
- [[02_Projects/AIVC/reviews/2026-12-12-NIA-K99-study-section-review|NIA K99 study-section review — 2026-12-12 (8/9; getting weaker; no project milestone closed while comparator and validation standards advanced)]]
- [[02_Projects/AIVC/literature/2026-12-23-literature-radar|Literature radar — 2026-12-23 (PING baseline, design validity, regulatory/spatial priors)]]
- [[02_Projects/AIVC/literature/2026-12-21-literature-radar|Literature radar — 2026-12-21 (measured-versus-imputed reliability and downstream validity)]]
- [[02_Projects/AIVC/literature/2026-12-18-literature-radar|Latest literature radar — 2026-12-18 (quantitative representations, calibrated retrieval, condition validity, graph-distance holdouts, and perturbation-panel coverage)]]
- [[02_Projects/AIVC/reviews/2026-12-06-NIA-K99-study-section-review|NIA K99 study-section review — 2026-12-06 (8/9; stagnant relative to December 5; no material evidence change)]]
- [[02_Projects/AIVC/reviews/2026-12-05-NIA-K99-study-section-review|NIA K99 study-section review — 2026-12-05 (8/9; getting weaker; no project milestone closed while comparator and validation standards advanced)]]
- [[02_Projects/AIVC/literature/2026-12-04-literature-radar|Literature radar — 2026-12-04 (sampling calibration, functional endpoints, program tokens, sequence priors, and variant perturbation)]]
- [[02_Projects/AIVC/reviews/2026-11-29-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-29 (8/9; stagnant relative to November 28; no material evidence change)]]
- [[02_Projects/AIVC/reviews/2026-11-28-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-28 (8/9; getting weaker; no new project evidence while comparator and audit standards advanced)]]
- [[02_Projects/AIVC/reviews/2026-11-22-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-22 (8/9; stagnant; no material evidence change since November 21)]]
- [[02_Projects/AIVC/reviews/2026-11-21-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-21 (8/9; getting weaker; competitive erosion without new project evidence)]]
- [[02_Projects/AIVC/literature/2026-11-27-literature-radar|Latest literature radar — 2026-11-27 (count/value audits, multimodal discordance, composition-versus-state separation, representation audits, and process-level graph hypotheses)]]
- [[02_Projects/AIVC/reviews/2026-11-15-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-15 (8/9; stagnant; no material evidence change)]]
- [[02_Projects/AIVC/reviews/2026-11-14-NIA-K99-study-section-review|Latest NIA K99 study-section review — 2026-11-14 (8/9; stagnant; planning improved, no material evidence change)]]
- [[02_Projects/AIVC/reviews/2026-11-08-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-08 (8/9; stagnant; no material evidence change)]]
- [[02_Projects/AIVC/reviews/2026-11-07-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-07 (8/9; stagnant; controls strengthened, no material evidence change)]]
- [[02_Projects/AIVC/literature/2026-11-13-literature-radar|Literature radar — 2026-11-13 (spatial transformers, dynamics, foundation-model boundaries and domain shift)]]
- [[02_Projects/AIVC/reviews/2026-11-01-NIA-K99-study-section-review|NIA K99 study-section review — 2026-11-01 (8/9; stagnant; no material evidence change)]]
- [[02_Projects/AIVC/reviews/2026-10-31-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-31 (8/9; stagnant; comparator field strengthened, no new project result)]]
- [[02_Projects/AIVC/literature/2026-10-30-literature-radar|Literature radar — 2026-10-30 (evaluation, variant-to-function and SCZ context)]]
- [[02_Projects/AIVC/reviews/2026-10-25-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-25 (8/9; stagnant; no material change)]]
- [[02_Projects/AIVC/literature/2026-10-28-literature-radar|Literature radar — 2026-10-28 (unification, flow matching and donor-aware evaluation)]]
- [[02_Projects/AIVC/literature/2026-10-26-literature-radar|Literature radar — 2026-10-26 (independent-unit splits and uncertainty evaluation)]]
- [[02_Projects/AIVC/reviews/2026-10-24-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-24 (8/9; stagnant; representation-versus-context novelty audit)]]
- [[02_Projects/AIVC/reviews/2026-10-18-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-18 (8/9; stagnant; no material change)]]
- [[02_Projects/AIVC/reviews/2026-10-17-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-17 (nuisance-aware validation update)]]
- [[02_Projects/AIVC/reviews/2026-10-11-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-11 (unchanged evidence)]]
- [[02_Projects/AIVC/reviews/2026-10-10-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-10]]
- [[02_Projects/AIVC/reviews/2026-10-06-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-06]]
- [[02_Projects/AIVC/reviews/2026-10-04-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-04]]
- [[02_Projects/AIVC/reviews/2026-10-03-NIA-K99-study-section-review|NIA K99 study-section review — 2026-10-03]]
- [[02_Projects/AIVC/reviews/2026-09-27-NIA-K99-study-section-review|NIA K99 study-section review — 2026-09-27]]
- [[02_Projects/AIVC/reviews/2026-09-26-NIA-K99-study-section-review|NIA K99 study-section review — 2026-09-26]]
- [[02_Projects/AIVC/reviews/2026-09-20-NIA-K99-study-section-review|NIA K99 study-section review — 2026-09-20]]
- [[02_Projects/AIVC/reviews/2026-09-19-NIA-K99-study-section-review|Previous NIA K99 study-section review — 2026-09-19]]
- [[02_Projects/AIVC/reviews/2026-09-13-NIA-K99-study-section-review|Earlier NIA K99 study-section review — 2026-09-13]]
- [[02_Projects/AIVC/reviews/2026-09-12-NIA-K99-study-section-review|Earlier NIA K99 study-section review — 2026-09-12]]
- [[09_Planning/weekly-strategies/2026-09-13-AIVC-GeneBridge-weekly-strategy|Weekly research strategy — 2026-09-13]]
