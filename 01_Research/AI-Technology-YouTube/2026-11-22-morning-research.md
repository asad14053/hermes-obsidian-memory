---
tags: [ai-news, youtube-research, reels, morning-brief]
date: 2026-11-22
status: verified-with-live-caveats
model_review: GPT-5.6 Sol
---

# AI/technology morning research: 2026-11-22

Research cutoff: 07:00 UTC on November 22. I searched the previous 24 hours first, then widened the window to seven days. One story changed materially overnight: the Lean and Mathlib communities issued a joint statement certifying the formal Riemann proof, while the live independent verification record still had two long-running checks in progress at 04:35 UTC.[150][151]

I did not count another article about Anthropic's IPO as a new development. Google Genie 4, Meta's AI-for-science summit, NVIDIA supply-chain commitments and the president's overseas-data-center tax threat were checked but ranked below the three selections. The tax threat is not yet a published rule with a rate or legal mechanism.

The scores are GPT-5.6 Sol editorial judgments, not measured audience demand. Weighted shortlist totals use public interest 25%, timeliness 20%, evidence 20%, novelty 10%, channel fit 10% and reel potential 15%; the calculation is saved in [[evidence/2026-11-22-editorial-scores.json]].

## Editorial ranking

| Rank | Candidate | Weighted score | Decision |
|---|---|---:|---|
| 1 | Lean community certifies the Claude-assisted Riemann proof | 10.00 | MAKE TODAY |
| 2 | OpenAI says it cut protected-reasoning extraction below 1% | 8.55 | SAVE for the week of November 23 |
| 3 | US chip controls now reach rented compute in foreign data centers | 8.50 | SAVE for the week of November 30 |
| 4 | Google Genie 4 world model and API | 8.45 | Below today's cut |
| 5 | Trump overseas-data-center tax threat | 8.20 | Wait for an actual policy instrument |
| 6 | Meta open-source AI-for-science summit | 6.80 | Ignore as a standalone video |

## Story 1: the formal Riemann proof has crossed a new verification line

### WHAT HAPPENED

Confirmed: on November 21, the Lean and Mathlib communities said they had checked the theorem statement, compilation, statement matching and proof validity, then wrote: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct."[151]

The live record maintained by MIT mathematician Andrew Sutherland was updated at 04:35 UTC on November 22. It says all 175,187 modules compile, only Lean's three standard axioms appear in the five headline theorems, Lean replayed every module, two independently written kernels accepted the full export, two separate comparison tools matched all five results to the challenge statements, and a sandboxed rebuild reproduced the export byte for byte.[150]

Not finished at the cutoff: Sutherland still listed the full `lake comparator` run and a Lean-kernel replay of the export as running. Their statement-matching and axiom stages had already passed, and other independent implementations had completed those checks.[150]

Also not finished: a readable proof, broad human understanding and the process required for the Clay prize. Clay will not consider a solution until it appears in a qualifying outlet, two years have passed and the global mathematics community generally accepts it.[187][189]

### WHY IT MATTERS

Yesterday's safe headline was "claimed proof with strong machine checks." Today's headline can be stronger and more precise: the relevant formal-methods communities have certified the formal statement and proof.[150][151]

This is a rare case where machine verification has moved ahead of human explanation. The released artifact can pass independent kernels and statement-matching tools even though mathematicians are still working out a teachable account of why the argument works.[150][151][187]

That creates a new scientific workflow worth explaining on its own: a human chooses the direction, an AI helps produce a huge formal construction, proof assistants check the logic, independent systems replay it, and specialists later recover the ideas.[150][151]

### WHAT MOST COVERAGE MISSES

"Certified formal proof" is not the same as "the whole mathematical community understands and accepts the proof." The first claim now has strong direct support; the second does not.[150][151][187]

The generalized result also has a boundary. The verified GRH statements concern Dirichlet L-functions; Sutherland explicitly says the checks do not cover Dedekind zeta functions, Hecke L-functions or automorphic L-functions in general.[150]

The remaining live checks should not be hidden, but they should not be described as if no independent verification had finished. Several kernels and two comparison implementations have already passed.[150]

The million-dollar prize is a separate institutional process, not an automatic reward for a successful Lean build.[189]

### VIDEO ANGLE

Turn the update into a verification ladder rather than another victory post:

1. correct theorem statement
2. reproducible compilation
3. axiom audit
4. statement comparison
5. independent proof kernels
6. sandboxed rebuild
7. readable mathematics
8. community acceptance
9. Clay process

The episode's tension is simple: the formal community is willing to certify the proof before the mathematical community can explain it in ordinary prose.[150][151][187]

### HOOK

"Yesterday, the careful headline was that Claude may have helped prove the Riemann hypothesis. Overnight, the Lean community certified the formal proof. The strange part is that people still cannot explain all 17 million lines."[150][151]

### 3 TITLE IDEAS

1. Claude's Riemann proof just passed its biggest verification test
2. The proof is certified. Now humans have to understand it
3. AI may have solved the Riemann hypothesis before we can explain why

### PRIMARY SOURCE

Lean and Mathlib communities joint statement.[151]
https://leanprover-community.github.io/blog/posts/riemann-hypothesis[151]

Andrew Sutherland's live verification record.[150]
https://math.mit.edu/~drew/grh[150]

### HIGH-QUALITY SECONDARY SOURCE

Associated Press covers the claim, the 17-million-line Lean artifact and the gap between verification and understanding.[187]
https://apnews.com/article/anthropic-claude-math-solution-ai-4fe8b69a891f160f9e7f0c85af8c55c8[187]

### SOURCE QUALITY

HIGH for the formal statement, artifact checks and community certification.[150][151]

MEDIUM for final historical or prize status because the remaining long-running checks, readable proof, publication and broad mathematical acceptance are still open.[150][187][189]

### VIRAL POTENTIAL

10/10

### EVERGREEN VALUE

10/10

### ACTION

MAKE TODAY. This is a material update to the current ReelFactory candidate, not a duplicate of yesterday's claim.

## Story 2: OpenAI says model thieves were extracting hidden reasoning

### WHAT HAPPENED

Confirmed as an OpenAI disclosure: the company says an adaptive red-team recovered protected reasoning from an earlier request in 54.0% of attempts against GPT-6 Astra with its original safeguards. OpenAI reports 0.2% against GPT-6.2 Astra with updated safeguards.[83]

For attacks aimed at reasoning from the current request, the reported rate fell from 22.9% to 0.9%. Both comparisons come from OpenAI's internal automated evaluation, not an outside reproduction.[83][85]

OpenAI also reports that student models trained on exact reasoning traces generally beat students trained on reasoning summaries after supervised fine-tuning, and retained an advantage at the largest tested inference budget after reinforcement learning.[83]

Its defenses now combine model training, input and output classifiers, account-level investigations and API rules. GPT-6.2 ties protected reasoning to the conversation history that produced it; editing an earlier message causes the API to drop later reasoning, and older model families cannot read GPT-6.2 protected reasoning.[83]

### WHY IT MATTERS

Model theft is no longer only about downloading weights. A rival can query a closed model, collect answers or hidden traces, and train a smaller system to imitate some of its capabilities.[83]

The security problem is sharper in cyber and biology. A copied capability may arrive without the original provider's refusal behavior, classifiers, account controls or monitoring.[83]

This also explains a product behavior developers may otherwise read as a bug: changing the beginning of a conversation can invalidate later protected reasoning because the reasoning is cryptographically and logically bound to that history.[83]

### WHAT MOST COVERAGE MISSES

The 54.0% and 0.2% figures do not isolate one variable. They compare different model versions and different safeguard stacks, so they show the performance of the new deployed package, not how much each defense contributed.[83]

The results are company-run. They are useful because OpenAI describes the attack setup and reports hard numbers, but no independent team has reproduced the headline reduction in the retrieved sources.[83][85]

The exact traces appear more useful for capability transfer than summaries at the largest tested budget, but the summary-trained student did better at lower budgets after reinforcement learning. "Hidden reasoning is always better training data" would overstate OpenAI's result.[83]

The policy argument is separate from the technical finding. OpenAI uses the disclosure to support sanctions and tighter chip controls; a video should distinguish measured attack rates from the company's preferred legislation.[83]

### VIDEO ANGLE

Explain the AI supply chain as teacher, extraction campaign, student and stripped safeguards. Then test four questions:

1. What was extracted?
2. How did the student improve?
3. Which defenses stopped the attack?
4. Who independently checked the result?

The strongest framing is not "OpenAI made model theft impossible." It is "a frontier lab says hidden reasoning was alarmingly copyable, and its fix changes both security and API behavior."[83][85]

### HOOK

"OpenAI says attackers could recover GPT-6 Astra's hidden reasoning in 54 out of 100 attempts. Its new number is 0.2. The catch is that both numbers come from OpenAI's own test."[83][85]

### 3 TITLE IDEAS

1. How attackers steal an AI model without stealing its weights
2. OpenAI says it cut hidden-reasoning theft from 54% to 0.2%
3. The new AI security war is over reasoning traces

### PRIMARY SOURCE

OpenAI's technical disclosure contains the reported tests and safeguards.[83]
https://openai.com/index/combatting-adversarial-distillation/[83]

### HIGH-QUALITY SECONDARY SOURCE

The Hindu BusinessLine summary keeps the results attributed to OpenAI and identifies them as internal adaptive evaluations.[85]
https://www.thehindubusinessline.com/info-tech/openai-strengthens-gpt-62-astra-safeguards-against-unauthorised-ai-reasoning-extraction/article71727200.ece[85]

### SOURCE QUALITY

HIGH for what OpenAI claims, the disclosed evaluation design and the stated API defenses.[83]

MEDIUM for real-world efficacy because the main figures are internal and the retrieved secondary coverage does not reproduce the attacks.[83][85]

### VIRAL POTENTIAL

9/10

### EVERGREEN VALUE

9/10

### ACTION

SAVE for the week of November 23. It needs one simple animation showing a teacher model, extracted traces and a student model.

## Story 3: US chip controls now follow compute into the cloud

### WHAT HAPPENED

The Commerce Department's interim final rule took effect on November 19. It adds controls for advanced US-origin computing used by foreign data centers that remotely supply large amounts of compute to companies headquartered in Country Group D:5 or Macau.[123]

The rule reaches later changes in use, not only the original chip shipment. An overseas data center that begins supplying covered compute after deployment may need a license; a covered provider already doing so gets 90 days from the effective date to seek one.[123]

It also adds destination-based licensing for advanced chips sent to Indonesia, Malaysia, Singapore, Thailand and Brazil, subject to exceptions and reporting rules for certain US-headquartered users.[63][123]

At the same time, the rule revokes the prior AI Diffusion Rule's model-weight controls and country tiers. Commerce says it prefers targeted destination and end-use controls.[123]

### WHY IT MATTERS

Export controls used to be easiest to picture as a box of GPUs crossing a border. This rule follows the useful thing the chips produce: remote compute.[123][125]

That changes the compliance burden for cloud providers and data centers. They may need to know who ultimately uses the compute, what volume they receive and whether an intermediary is supplying a covered company.[63][123]

It also shows how AI policy is moving from hardware ownership toward access. A company may never possess a restricted chip and still fall inside the policy problem by renting enough of its processing power.[123][125]

### WHAT MOST COVERAGE MISSES

This is not a blanket ban on foreign cloud use. The rule is tied to defined items, destinations, end users, end uses and compute thresholds, with exceptions and case-by-case review.[123]

It is also not simply "more restrictions everywhere." The same rule removes model-weight controls and country tiers from the older AI Diffusion framework while adding a more targeted remote-compute regime.[123]

The new duties depend on knowledge, ownership, control, volume and destination. A viewer-friendly script can simplify the flow, but the final version needs export-control review before stating that any named company is covered.[123]

### VIDEO ANGLE

Start with one question: if China cannot buy the chip, can it rent the chip's work from a data center somewhere else?

Draw four boxes: chipmaker, foreign data center, intermediary and final model developer. Walk the same compute through the old physical-export view and the new remote-access view.[123][125]

Then show the trade: the government removed broad model-weight and country-tier rules while adding targeted controls on where large-scale compute goes.[123]

### HOOK

"The US did not just tighten rules on exporting AI chips. It started regulating who can rent their computing power after the chips are already inside a foreign data center."[123][125]

### 3 TITLE IDEAS

1. The US closed the cloud loophole in AI chip controls
2. You may not own the chip, but renting its compute can now trigger export rules
3. AI export controls are moving from GPUs to cloud access

### PRIMARY SOURCE

The Federal Register published `Addressing Remote Access to Advanced Semiconductors`.[123]
https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors[123]

The Bureau of Industry and Security explains the rule's stated purpose.[125]
https://www.bis.gov/press-release/bis-issues-rule-addressing-remote-access-american-super-intelligence-technology[125]

### HIGH-QUALITY SECONDARY SOURCE

Associated Press reports on the end-user duties, destination licenses and cloud-access loophole.[63]
https://apnews.com/article/nvidia-export-controls-chips-china-remote-access-60f868d3bb430b85a8657b27d421096e[63]

### SOURCE QUALITY

HIGH. The legal text and effective date come from the Federal Register, BIS states the policy purpose, and AP supplies independent reporting and reactions.[63][123][125]

### VIRAL POTENTIAL

8/10

### EVERGREEN VALUE

9/10

### ACTION

SAVE for the week of November 30. Get an export-control lawyer to review the named destinations, thresholds and exceptions before script lock.

## Three parent-video scripts designed for ten reels

The parent scripts place a new claim or reversal roughly every 60 to 90 seconds. Each section can stand alone as a reel with its own setup, evidence and payoff. Durations are editorial allocations, not timed narration.

### Script 1: the proof machines certified before humans understood

BEST TOPIC/WINDOW: Riemann formal-verification update, publish November 22.

GPT-5.6 SOL EDITORIAL SCORE: 10/10.

PARENT VIDEO: approximately 14 to 16 minutes.

THESIS: Formal verification has crossed the line from one researcher's claim to community certification.[150][151]
Human explanation and institutional acceptance remain unfinished.[187][189]

1. 00:00, "Overnight, the headline changed." Contrast yesterday's cautious claim with the Lean and Mathlib certification.[151]
2. 01:10, "The theorem statement was a trap reviewers checked first." Explain why proving the wrong formal statement perfectly would not count.[150][151]
3. 02:25, "All 175,187 modules compile." Show compilation as the first rung, not the final verdict.[150]
4. 03:40, "Three standard axioms, no secret assumption." Explain the axiom audit without implying that axioms are flaws.[150]
5. 05:00, "Two independent kernels accepted the export." Separate independent proof checking from merely rerunning the same build.[150]
6. 06:20, "The statement-matching tools passed." Explain how `con-leche` and `con-ron` tested the five claimed theorems against the challenge.[150][151]
7. 07:45, "Two checks were still running at 04:35 UTC." Keep the live caveat visible and dated.[150]
8. 09:05, "Correct is not the same as understood." Use the AP expert quote to separate machine confidence from human comprehension.[187]
9. 10:35, "GRH does not mean every generalized zeta claim." Keep the verified scope to Dirichlet L-functions.[150]
10. 12:10, "The million dollars cannot arrive next week." Close with publication, the two-year wait and general acceptance.[189]

Ten-reel plan: reels 1 to 6 carry the verification ladder; reels 7 to 10 handle the live checks, human understanding, scope and prize rules.

### Script 2: how to steal an AI without stealing the weights

BEST TOPIC/WINDOW: OpenAI adversarial distillation, week of November 23.

GPT-5.6 SOL EDITORIAL SCORE: 9.1/10.

PARENT VIDEO: approximately 12 to 14 minutes.

THESIS: Closed models can leak capability through their outputs and reasoning traces, so model security now includes conversations, tools, accounts and cloud enforcement.[83][85]

1. 00:00, "You do not need the weights to copy part of a model." Define distillation with one teacher and one student.[83]
2. 01:05, "OpenAI's old extraction number was 54%." State exactly which earlier-request attack the number describes.[83]
3. 02:10, "The new number is 0.2%, but it is not a clean A/B test." Separate the model upgrade from the safeguard upgrade.[83]
4. 03:20, "Current-request attacks fell to 0.9%." Put the second attack type beside the first instead of blending them.[85]
5. 04:30, "Exact reasoning transferred more cyber skill at the largest budget." Explain why traces may be more valuable than summaries.[83]
6. 05:50, "At lower budgets, the summary-trained student sometimes did better." Keep the result from turning into a slogan.[83]
7. 07:05, "Editing the first message can erase later reasoning." Show how conversation-prefix binding changes API behavior.[83]
8. 08:20, "A tool call can leak what the final answer hides." Explain why output classifiers also inspect tool arguments.[83]
9. 09:35, "Thousands of accounts can become one extraction campaign." Move from request-level defense to network investigation.[83]
10. 11:00, "The measurement and the policy ask are different claims." End by separating OpenAI's internal results from its case for sanctions and chip legislation.[83]

Ten-reel plan: reels 1 to 4 explain the attack and metrics; reels 5 to 8 explain capability transfer and API defenses; reels 9 and 10 cover campaign enforcement and policy.

### Script 3: export controls follow the compute

BEST TOPIC/WINDOW: remote-access chip controls, week of November 30 after legal review.

GPT-5.6 SOL EDITORIAL SCORE: 8.8/10.

PARENT VIDEO: approximately 12 to 14 minutes.

THESIS: The new rule treats large-scale remote access to advanced US-origin compute as part of the export-control problem, even when the end user never possesses the chip.[123][125]

1. 00:00, "If you cannot buy the GPU, can you rent its work?" Set up the cloud loophole.[63][125]
2. 01:10, "The chip may already be in another country." Separate physical location from the final user's access.[123]
3. 02:20, "The rule follows compute after deployment." Explain later changes in end use and the 90-day license window.[123]
4. 03:35, "Not every rented GPU hour is covered." Introduce defined items, users, destinations and volume thresholds.[123]
5. 04:50, "Five transit hubs now face added licensing." Name Indonesia, Malaysia, Singapore, Thailand and Brazil with the US-user exception.[63][123]
6. 06:05, "The data center has to know its customer." Explain direct and indirect ownership, control and end-user checks.[63][123]
7. 07:20, "An intermediary does not automatically break the chain." Show direct and indirect access in the rule's logic.[123]
8. 08:35, "The same rule removed model-weight controls." Explain why this is a redesign, not a one-direction crackdown.[123]
9. 09:50, "China called it long-arm jurisdiction." Present the objection as an attributed response, not a legal conclusion.[63]
10. 11:10, "The next export-control fight is about access logs." Close on the evidence cloud providers may need to retain and the legal questions still open.[123]

Ten-reel plan: reels 1 to 4 teach the physical-chip versus rented-compute distinction; reels 5 to 8 explain compliance and the policy redesign; reels 9 and 10 cover the dispute and what comes next.

## Verification notes

- The previous-24-hour sweep covered OpenAI, Anthropic, Google DeepMind, Meta AI, NVIDIA, Microsoft AI, open-weight releases, agents, robotics, multimodal systems, research, infrastructure and policy.
- The Riemann story is included again only because the November 21 joint certification and November 22 verification update materially changed the supported wording.[150][151]
- OpenAI's percentages remain company-reported internal results. The brief does not call them independently reproduced.[83][85]
- The remote-compute story is based on the published legal text, not only a press release or news article.[123]
- Genie 4 missed the cut by 0.05 points. It remains a strong visual backup but was released on November 18, and today's three stories have either a decisive overnight update or stronger policy/security consequence.
- The overseas-data-center tax threat was not selected because no published rate, statutory authority or implementation mechanism was found at the cutoff.
- Search result captures, the current live Sutherland page, source excerpts and the citation ledger are saved under [[evidence/2026-11-22-source-extracts]].

## Sources

[63] https://apnews.com/article/nvidia-export-controls-chips-china-remote-access-60f868d3bb430b85a8657b27d421096e — Trump administration moves to restrict China from indirect access to AI technology | AP News
    > "Under the new rule, overseas data centers that serve companies in countries including China, Russia, Iran and Cuba are required to identify their end users. There also will be additional licensing requirements for sales of chips for Indonesia, Malaysia, Singapore, Thailand or Brazil — countries that "present a higher-than-normal risk of diversion" to unauthorized destinations, the rule says."
[83] https://openai.com/index/combatting-adversarial-distillation — Combatting adversarial distillation | OpenAI
    > "We've strengthened our defenses against protected reasoning extraction in GPT‑6.2 Astra and GPT‑6.2 Sol. In an internal adaptive evaluation using strong automated red-teaming, we tested whether attackers could recover protected reasoning the model had generated while answering an earlier prompt. The average attack success rate fell from 54.0% against GPT‑6 Astra with its original safeguards to 0.2% against GPT‑6.2 Astra with its updated safeguards."
    > "After supervised fine-tuning, the student trained on exact reasoning traces generally outperformed the student trained on reasoning summaries. After reinforcement learning, the exact-trace student still scored higher at the largest inference budget tested on both benchmarks shown, while the summary-trained student scored higher at lower budgets."
[85] https://www.thehindubusinessline.com/info-tech/openai-strengthens-gpt-62-astra-safeguards-against-unauthorised-ai-reasoning-extraction/article71727200.ece — OpenAI cuts AI reasoning extraction attacks to 0.2% with stronger safeguards - The HinduBusinessLine
    > "The success rate for attacks targeting reasoning generated in the current request also declined to 0.9 per cent from 22.9 per cent, according to internal adaptive evaluations involving automated red-teaming."
[123] https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors — Federal Register
       :: 
      Addressing Remote Access to Advanced Semiconductors
    > "In this interim final rule (IFR), the Department of Commerce is establishing new rules to prevent certain foreign actors from leveraging advanced computing power based on U.S. technology to threaten U.S. national security and foreign policy interests. First, this rule establishes new restrictions which will apply for exports, reexports, or transfers (in-country) to overseas data centers that remotely supply significant volumes of compute to companies headquartered in Country Group D:5 or Macau."
    > "This IFR revokes the controls on model weights published in the AI Diffusion Rule. BIS has determined that a more effective approach to address national security and foreign policy concerns that arise from the transfer of model weights is through the use of specified destination-based or end-use license requirements."
    > "This rule is effective November 19, 2026."
[125] https://www.bis.gov/press-release/bis-issues-rule-addressing-remote-access-american-super-intelligence-technology — BIS Issues Rule Addressing Remote Access to American ...
    > "The rule is designed to ensure that existing restrictions on access to sensitive American technology cannot be circumvented through remote computing arrangements involving data centers in third countries."
[150] https://math.mit.edu/~drew/grh — RH Lean proof: verification files
    > "Andrew Sutherland (MIT), checks run with Claude Code. Page last updated 2026-11-22 04:35 UTC. Results below are as of that time and this page will be updated as the remaining checks finish."
    > "The published Lean source compiles without errors, the five headline theorems depend only on the three standard axioms, every module has been replayed through the Lean kernel, two independently written kernels, nanoda and con-leche, accept the full exported proof, and lean4lean accepts every compiled module. The --compare modes of con-leche and of its Rust port con-ron, independent implementations of Comparator's statement matching, each confirm all five theorems against the challenge. An independent sandboxed lake build of the archive reproduces the export byte for byte. The lake comparator run and the Lean-kernel replay of the export are still in progress."
[151] https://leanprover-community.github.io/blog/posts/riemann-hypothesis — Lean verification of the Riemann Hypothesis | Lean community blog
    > "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct."
    > "We look forward to all the activity in the mathematical community that will help explain the new ideas in this proof."
[187] https://apnews.com/article/anthropic-claude-math-solution-ai-4fe8b69a891f160f9e7f0c85af8c55c8
    > "Does that mean I understand it? Not yet. But the computer is extraordinarily picky, way pickier than I am and so if you can satisfy the computer, there's a very, very good chance you're going to satisfy me too. But I have to do the work."
[189] https://www.claymath.org/millennium-problems/rules
    > "Before CMI will consider a proposed solution, all three of the following conditions must be satisfied: (i) the proposed solution must be published in a Qualifying Outlet (see §6), and (ii) at least two years must have passed since publication, and (iii) the proposed solution must have received general acceptance in the global mathematics community"
