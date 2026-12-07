---
tags: [AIVC, literature-radar, virtual-cell, perturb-seq, cell-state-programs, genomic-foundation-model, variant-perturb-seq]
date: 2026-12-04
previous_radar: 2026-12-02
---

# AIVC Literature Radar — 2026-12-04

Coverage: papers newly posted/indexed after the 2026-12-02 10:05 UTC radar through 2026-12-04 10:00 UTC. Exact-title search of prior radar session history found none of these five. All are unreviewed preprints and results are author-reported. No new schizophrenia-specific paper met the methodological bar.

## 1. SCAPE — READ NOW

**Citation:** Csendes G, Czakó B, Gyüre Z, Mérő L, Sanz G, Sztilkovics M, Szalay KZ, Szalai B. *Sampling-Calibrated Adjustment of Perturbation Effects harmonizes Perturb-Seq datasets and improves Virtual Cell models.* bioRxiv 2026.11.30.769898v1; posted 2026-12-02. https://doi.org/10.64898/2026.11.30.769898

- **Research problem:** Perturb-seq pseudobulk effect magnitudes may differ across laboratories for technical rather than biological reasons, corrupting cross-study Virtual Cell training and evaluation.
- **Method:** Analysis of seven large CRISPRi Perturb-seq datasets plus control-cell downsampling; SCAPE calibrates each perturbation magnitude against the apparent effect expected from finite-cell sampling.
- **Key result:** Response directions were moderately reproducible, but magnitudes clustered strongly by laboratory and inflated when fewer cells represented a perturbation. Downsampled controls reproduced the artifact. SCAPE reduced lab-specific magnitude similarity, strengthened association with DepMap essentiality, and improved cross-context and joint transcriptomic–viability prediction.
- **What is new:** Identifies cells-per-perturbation as a systematic distortion of effect magnitude and turns the null sampling distribution into a correction for Virtual Cell inputs/targets.
- **What is bad:** The abstract reports no effect sizes; evidence is limited to seven CRISPRi datasets. Calibration may remove genuine rare/heterogeneous responses correlated with cell yield, and company authors have a declared commercial conflict.
- **Why it matters for AIVC:** Model gains can be fake if train/test perturbations have different replicate-cell counts. SCAPE or an equivalent sampling-null calibration belongs before architecture comparison.
- **Future idea:** Benchmark raw, precision-weighted, and SCAPE-calibrated effects under donor × diagnosis × target holdouts, while preserving a separate heterogeneity/abundance output so biological selection is not normalized away.

## 2. FuncMap / TFuncDB — READ NOW

**Citation:** Mao Y, Dann E, Zou J, et al. *Predicting T Cell Function Beyond the Transcriptome.* bioRxiv 2026.12.02.770971v1; posted 2026-12-03. https://doi.org/10.64898/2026.12.02.770971

- **Research problem:** Virtual-cell models mainly predict RNA, while therapeutic cell engineering needs functional outcomes such as proliferation, persistence, and secretion.
- **Method:** AI agents curated TFuncDB (1,237,673 gene-level measurements from 181 assays and 38 papers); FuncMap adapts a tabular foundation-model transformer to predict context-dependent functional effects across screens.
- **Key result:** FuncMap outperformed existing methods on unseen screens and independent studies. In held-out genome-wide in-vivo T-cell screens, 57% of confirmed enriched hits ranked in the top 10% of genome-wide predictions and 38% ranked in the top 1%.
- **What is new:** Learns transferable perturbation→function maps across heterogeneous assays instead of treating transcriptomic fidelity as the endpoint.
- **What is bad:** T-cell-only evidence may not transfer to neural systems; literature curation can inherit publication, assay, and agent-extraction bias. Hit enrichment is not calibrated phenotype magnitude, and the abstract does not expose all comparator results or leakage controls.
- **Why it matters for AIVC:** The strongest K99 framing is not “predict RNA better” but “predict disease-relevant function beyond RNA.” AIVC should include electrophysiology, morphology, viability, and cell-state composition endpoints.
- **Future idea:** Build a NeuroFuncDB linking SCZ-relevant perturbations to electrophysiology, synapse density, neurite morphology, viability, and secreted factors, then train a context-aware functional head jointly with transcriptomic response.

## 3. Cell State Language (CSL) — READ NOW

**Citation:** Liu L, Yan J. *What is a cell state? A Schrödinger-inspired cell state language for foundation models of life.* bioRxiv 2026.12.02.770721v1; posted 2026-12-02. https://doi.org/10.64898/2026.12.02.770721

- **Research problem:** Cellular foundation models lack a natural token; genes, expression bins, and whole cells may be noisy or biologically mismatched units.
- **Method:** Defines co-regulated cross-modal programs as words, cells as sparse sentences, tissues as discourse, and perturbations as verbs; tests three of eight falsifiable predictions on public Perturb-seq data.
- **Key result:** In K562 controls, median single-gene reliability was 0.07 versus 0.77–0.87 for 64–128-gene program readouts. Across 674 essential-gene knockouts, one program explained median 57% of held-out effects versus 30% for the best PCA component; about 180 single genes were needed to explain half. Complex subunits selected consistent programs. Combination effects were more additive in program space than random gene sets, but not significantly more than single genes.
- **What is new:** Makes the tokenization question empirically falsifiable and links program size to measurement reliability rather than assuming gene tokens are natural.
- **What is bad:** Much of the framework is conceptual and Schrödinger-inspired rather than uniquely derived. Tests are mostly one K562 CRISPR setting; learned programs can hide gene-specific mechanisms, and the combination-additivity result did not beat the single-gene comparison significantly.
- **Why it matters for AIVC:** Directly challenges a gene-token graph transformer. Program tokens may be a better state space, with genes retained as a mechanistic decoder/audit layer.
- **Future idea:** Compare gene, pathway/program, and hierarchical gene↔program tokenizers under identical parameter budgets on donor-held-out SCZ perturbations, testing reliability, response prediction, rare-state preservation, and edge/intervention fidelity separately.

## 4. RegBench / AlphaGemini / s2fgrn — SAVE

**Citation:** Li B, Zhang K. *Advancing gene regulatory network inference with a lightweight genomic foundation model.* bioRxiv 2026.12.02.770952v1; posted 2026-12-03. https://doi.org/10.64898/2026.12.02.770952

- **Research problem:** Genomic foundation models lack standardized sequence-regulation evaluation and are often too expensive for practical cell-type-specific GRN construction.
- **Method:** RegBench standardizes regulatory-genomics tasks; AlphaGemini distills AlphaGenome; s2fgrn combines the compact sequence-to-function model with scATAC-seq or scRNA-seq for cell-type-resolved networks.
- **Key result:** Sequence-to-function models generally beat DNA language models, with AlphaGenome best overall. AlphaGemini retained about 92% of AlphaGenome performance while using 10× less inference time and 6.6× less memory; s2fgrn recovered distinct retinal cell-type regulatory programs and candidate regulators.
- **What is new:** Connects systematic model comparison, aggressive distillation, and a deployable single-cell GRN workflow.
- **What is bad:** Retinal network evidence is descriptive, not perturbation-validated; 92% aggregate regulatory prediction does not guarantee preservation of rare, disease-specific edges. RNA-only use cannot recover accessibility information, and sequence potential is not context-specific causal regulation.
- **Why it matters for AIVC:** A compact sequence prior may be a stronger, cheaper graph initializer than static GO/PPI/coexpression and can complement state-specific perturbational evidence.
- **Future idea:** Initialize SCZ DLPFC edge logits from AlphaGemini sequence scores, update them with donor/state-specific RNA–ATAC and Perturb-seq evidence, and ablate each source against perturbation-validated edges and responses.

## 5. Variant Perturb-Seq — SAVE

**Citation:** Sundarrajan A, Sivakumar S, Takeuchi C, et al. *Variant Perturb-Seq classifies developmental variants by mechanism of action.* bioRxiv 2026.12.02.770927v1; posted 2026-12-03. https://doi.org/10.64898/2026.12.02.770927

- **Research problem:** Determine mechanisms of patient missense variants at scale while retaining endogenous genomic context and developmental relevance.
- **Method:** Optimized prime editing in human pluripotent stem cells plus single-cell transcriptomics during differentiation; applied to ClinVar cardiac-TF variants and TBX5 exon saturation mutagenesis, with orthogonal protein-interaction follow-up.
- **Key result:** Most variants produced regulator-specific transcriptional phenotypes; pathogenic TBX5 variants converged on disrupted cardiac-differentiation programs that classified pathogenicity. Two mutation-sensitive residue clusters formed one structural surface; L135R disrupted TBX5–GATA4 binding while L135R and H164Q produced distinct molecular/cellular outcomes.
- **What is new:** Moves Perturb-seq from gene knockout labels to endogenous allelic series and variant mechanism during human development.
- **What is bad:** Cardiac TFs and one deeply studied TBX5 exon limit generality; classification may exploit regulator/program identity, and broad cross-donor, cross-lineage, or prospective clinical-variant validation is not shown in the abstract.
- **Why it matters for AIVC:** SCZ risk is largely regulatory/polygenic; variant-aware perturbations could make the program disease-specific and test whether the model distinguishes alleles within one gene rather than only gene-level knockouts.
- **Future idea:** Run pooled prime-editing Perturb-seq for fine-mapped SCZ coding/regulatory variants in excitatory neurons and glia, hold out variants within genes, and require the AIVC to predict allele-specific molecular, state-composition, and functional effects.

## Program implication

Immediate change: sampling calibration should precede all model comparisons. Strategic change: move from gene-token/RNA-only prediction toward hierarchical program tokens and functional phenotypes. Graph priors should combine compact sequence-to-function evidence with state-specific multiomic and perturbational evidence. A disease-defining experimental direction is endogenous SCZ variant Perturb-seq with non-transcriptomic functional readouts.
