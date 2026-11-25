# Source extracts: 2026-11-21 AI/technology morning research

Retrieved during the 2026-11-21 07:00 UTC editorial run. These are verbatim excerpts used for citation evidence.

## [1] Levent Alpöge: Riemann hypothesis claim

URL: https://alpo.ge/remark.pdf

> I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.

> In fact, the method easily extends much further, resolving the so-called Generalized Riemann Hypothesis, and I expect, with more time, the Extended Riemann Hypothesis too.

> The argument is incredibly long at the moment, and while its formalization is finished and it is routine to produce a huge, unreadable document containing sufficient detail, in my view of my path I have just taken a step.

## [2] Andrew Sutherland: RH Lean proof verification

URL: https://math.mit.edu/~drew/grh

> The published Lean source compiles without errors, the five headline theorems depend only on the three standard axioms, every module has been replayed through the Lean kernel, and the independent nanoda kernel accepts the full exported proof.

> The `lake comparator` run and the Lean-kernel replay of the export are still in progress.

> The theorem `riemannHypothesis : RiemannHypothesis` in the submission's `Main.lean` , where `RiemannHypothesis` is Mathlib's own definition.

> "GRH" here means Dirichlet L-functions only.

## [3] Scientific American: independent checks of Riemann proof

URL: https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/

> Independent researchers, including Andrew Sutherland, a mathematician at M.I.T., have now separately compiled Alpöge’s result in Lean without issues.

> “The Lean proof has been compiled and independently re-checked by the Lean kernel with only the three standard axioms,” Sutherland says. “Honestly the chance that anything is fishy here is approximately zero.”

> Researchers are still making sure that nowhere in the proof was there a hack, dodge or shortcut that changed the meaning of the initial hypothesis or any other mathematical rules or truths.

## [4] Clay Mathematics Institute: Riemann hypothesis status

URL: https://www.claymath.org/millennium/riemann-hypothesis

> Unsolved

> The Riemann hypothesis asserts that all ‘interesting’ solutions of the equation ζ(s) = 0 lie on a certain vertical straight line.

## [5] Clay Mathematics Institute: Millennium Prize rules

URL: https://www.claymath.org/millennium-problems/rules

> Before CMI will consider a proposed solution, all three of the following conditions must be satisfied: (i) the proposed solution must be published in a Qualifying Outlet (see §6), and (ii) at least two years must have passed since publication, and (iii) the proposed solution must have received general acceptance in the global mathematics community

## [6] Anthropic: IPO closing announcement

URL: https://www.anthropic.com/news/ipo-close

> Today Anthropic, PBC announced the closing of its initial public offering of an aggregate of 1,127,000,000 shares of its Class A common stock at a public offering price of $83.00 per share, including the full exercise by the underwriters of their option to purchase an additional 147,000,000 shares of Class A common stock from Anthropic at the initial public offering price.

> The aggregate gross proceeds from the offering, before deducting underwriting discounts and commissions and other offering expenses, were approximately $93.5 billion, of which approximately $91.6 billion was received by Anthropic.

> Aggregate gross proceeds from the initial public offering, including the shares sold by the selling stockholders, and the concurrent private placement were approximately $119.5 billion, before deducting underwriting discounts and commissions and other offering expenses.

## [7] Reuters: Anthropic Nasdaq debut

URL: https://live.euronext.com/en/financial-news/anthropics-blockbuster-debut-tests-wall-streets-faith-ai-boom

> Shares of the world's first publicly traded frontier AI company opened at $111.50, which was 34% higher than the IPO price of $83 set on Wednesday. But the stock pared gains and ended the day at $97.17, up 17% from its IPO price.

> Anthropic's fully diluted $2 trillion valuation includes stock options and restricted stock units that the company has promised employees but which have not been vested into actual shares. Based on Anthropic's outstanding shares, the company's value reached as much as $1.5 trillion on Thursday, on par with Tesla.

> The company has nearly $900 billion in computing commitments with partners including Amazon and Alphabet's Google.

## [8] Thinking Machines Lab: Inkling 2 Mini

URL: https://thinkingmachines.ai/news/inkling-2-mini/

> Inkling 2 Mini is a looped transformer, running the middle layers of the model three times for every token.

> Inkling 2 Mini is a Mixture-of-Experts model with 26.4B total parameters, 3.4B active, and 5.4B weight activations per token to account for looping.

> The total memory footprint of Inkling 2 Mini is ~20GB, allowing it to run on local devices such as consumer laptops and desktop AI computers.

## [10] Artificial Analysis: Inkling 2 Mini measurements

URL: https://artificialanalysis.ai/models/inkling-2-mini

> Inkling 2 Mini scores 20 on the Artificial Analysis Intelligence Index, placing it well above average among comparable models (median: 10).

> When evaluating the Intelligence Index, it generated 161M tokens, which is very verbose in comparison to the median of 85.7M.

> On average, it costs $0.59 per task to evaluate Inkling 2 Mini on the Intelligence Index.

## [9] Hugging Face: Inkling 2 Mini local model

URL: https://huggingface.co/blog/inkling2mini

> We ship transformers, Llama App (llama.cpp), and MLX support. SGLang also provides day-zero inference support for production deployments on datacenter hardware.

## [11] Thinking Machines Lab: Inkling 2 Mini model card

URL: https://thinkingmachines.ai/model-card/inkling-2-mini/

> Apple silicon devices with 32GB or more memory (MacBooks, Mac minis and Studios)

> Knowledge and factual accuracy. It is less capable than Inkling 2 Small across most of our evaluations, with the largest gaps on factual recall and knowledge-heavy questions. It is more likely than larger models to state incorrect information with confidence.

> Agentic reliability. When using tools, it is less reliable than larger models at following detailed instructions and project conventions. It may take destructive actions, such as deleting or overwriting files, without confirmation, and may not report the outcome of its work accurately.
