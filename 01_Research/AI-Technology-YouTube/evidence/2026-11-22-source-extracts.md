# Source extracts: 2026-11-22 AI/technology morning research

Retrieval cutoff: 2026-11-22 07:00 UTC. These are verbatim passages preserved from the live pages used in the brief.

## [150] Andrew Sutherland, live RH Lean verification record

URL: https://math.mit.edu/~drew/grh
Direct no-cache capture saved as `2026-11-22-sutherland-live.html` and `2026-11-22-sutherland-live.txt`.

> Andrew Sutherland (MIT), checks run with Claude Code. Page last updated 2026-11-22 04:35 UTC. Results below are as of that time and this page will be updated as the remaining checks finish.

> The published Lean source compiles without errors, the five headline theorems depend only on the three standard axioms, every module has been replayed through the Lean kernel, two independently written kernels, nanoda and con-leche, accept the full exported proof, and lean4lean accepts every compiled module. The --compare modes of con-leche and of its Rust port con-ron, independent implementations of Comparator's statement matching, each confirm all five theorems against the challenge. An independent sandboxed lake build of the archive reproduces the export byte for byte. The lake comparator run and the Lean-kernel replay of the export are still in progress.

> Scope. "GRH" here means Dirichlet L-functions: all moduli and all characters. Dedekind zeta functions, Hecke L-functions and automorphic L-functions in general are not among the statements that were checked.

## [151] Lean and Mathlib communities joint statement

URL: https://leanprover-community.github.io/blog/posts/riemann-hypothesis
Published: 2026-11-21 13:55.

> We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct.

> The checkers `con-leche` and `con-ron` come with a formal proof, relative to set theory, that they cannot accept a false proof, thus addressing concerns that Lean's logic itself might have flaws that the proof could exploit.

> We look forward to all the activity in the mathematical community that will help explain the new ideas in this proof.

## [187] Associated Press on the proof claim

URL: https://apnews.com/article/anthropic-claude-math-solution-ai-4fe8b69a891f160f9e7f0c85af8c55c8
Published: 2026-11-21.

> Does that mean I understand it? Not yet. But the computer is extraordinarily picky, way pickier than I am and so if you can satisfy the computer, there's a very, very good chance you're going to satisfy me too. But I have to do the work.

## [189] Clay Mathematics Institute prize rules

URL: https://www.claymath.org/millennium-problems/rules

> Before CMI will consider a proposed solution, all three of the following conditions must be satisfied: (i) the proposed solution must be published in a Qualifying Outlet (see §6), and (ii) at least two years must have passed since publication, and (iii) the proposed solution must have received general acceptance in the global mathematics community

## [83] OpenAI on adversarial distillation

URL: https://openai.com/index/combatting-adversarial-distillation/
Published: 2026-11-20.

> We've strengthened our defenses against protected reasoning extraction in GPT‑6.2 Astra and GPT‑6.2 Sol. In an internal adaptive evaluation using strong automated red-teaming, we tested whether attackers could recover protected reasoning the model had generated while answering an earlier prompt. The average attack success rate fell from 54.0% against GPT‑6 Astra with its original safeguards to 0.2% against GPT‑6.2 Astra with its updated safeguards.

> After supervised fine-tuning, the student trained on exact reasoning traces generally outperformed the student trained on reasoning summaries. After reinforcement learning, the exact-trace student still scored higher at the largest inference budget tested on both benchmarks shown, while the summary-trained student scored higher at lower budgets.

> We have seen multiple unauthorized adversarial distillation campaigns on our platform this year, and shared initial findings in our September report. Our weekly enforcement actions against these campaigns have ranged in scale from thousands to tens of thousands of accounts, with the rate increasing significantly this past summer.

## [85] The Hindu BusinessLine on OpenAI's results

URL: https://www.thehindubusinessline.com/info-tech/openai-strengthens-gpt-62-astra-safeguards-against-unauthorised-ai-reasoning-extraction/article71727200.ece
Published: 2026-11-21.

> The success rate for attacks targeting reasoning generated in the current request also declined to 0.9 per cent from 22.9 per cent, according to internal adaptive evaluations involving automated red-teaming.

## [123] Federal Register interim final rule

URL: https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors
Published and effective: 2026-11-19.

> In this interim final rule (IFR), the Department of Commerce is establishing new rules to prevent certain foreign actors from leveraging advanced computing power based on U.S. technology to threaten U.S. national security and foreign policy interests. First, this rule establishes new restrictions which will apply for exports, reexports, or transfers (in-country) to overseas data centers that remotely supply significant volumes of compute to companies headquartered in Country Group D:5 or Macau.

> This new control is a logical extension of existing controls. At present, a license is required to export, reexport, or transfer (in-country) advanced SI semiconductors for entities headquartered in, or whose ultimate parent company is headquartered in, Country Group D:5 or Macau. Through this rule, BIS is imposing restrictions that will undermine those entities' ability to access significant volumes of advanced SI semiconductors remotely, including through connected cloud computing.

> This IFR revokes the controls on model weights published in the AI Diffusion Rule. BIS has determined that a more effective approach to address national security and foreign policy concerns that arise from the transfer of model weights is through the use of specified destination-based or end-use license requirements.

> This rule is effective November 19, 2026.

## [125] Bureau of Industry and Security release

URL: https://www.bis.gov/press-release/bis-issues-rule-addressing-remote-access-american-super-intelligence-technology
Published: 2026-11-16.

> The rule is designed to ensure that existing restrictions on access to sensitive American technology cannot be circumvented through remote computing arrangements involving data centers in third countries.

## [63] Associated Press on the remote-compute rule

URL: https://apnews.com/article/nvidia-export-controls-chips-china-remote-access-60f868d3bb430b85a8657b27d421096e

> Under the new rule, overseas data centers that serve companies in countries including China, Russia, Iran and Cuba are required to identify their end users. There also will be additional licensing requirements for sales of chips for Indonesia, Malaysia, Singapore, Thailand or Brazil — countries that "present a higher-than-normal risk of diversion" to unauthorized destinations, the rule says.

> The U.S. bans sales of the country's most advanced AI chips to China, seeking to maintain an edge in its rivalry with China for predominance in artificial intelligence. However, many lawmakers and policymakers believe the country's export control rules are not tough enough and filled with loopholes such as cloud computing that allows China to rent processing power built on American technology.
