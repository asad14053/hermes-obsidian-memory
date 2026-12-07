---
tags: [ai-news, youtube-research, reels, morning-brief]
date: 2026-11-28
status: verified-with-caveats
model_review: GPT-5.6 Sol
---

# AI/technology morning research: 2026-11-28

Research cutoff: 07:39 UTC on November 28. I searched the previous 24 hours first, then widened the window to seven days. The strict 24-hour sweep produced follow-ups and smaller open-model releases, but no major primary-source launch strong enough to displace the three stories below. I did not manufacture a breaking story to fill the daily window.

The scores are GPT-5.6 Sol editorial judgments, not audience measurements. The weighted shortlist uses public interest 25%, timeliness 20%, evidence 20%, novelty 10%, channel fit 10%, and reel potential 15%.

## Editorial ranking

| Rank | Candidate | Weighted score | Decision |
|---|---|---:|---|
| 1 | NVIDIA reinstates Jensen Huang 11 days after his resignation | 9.30 | MAKE TODAY |
| 2 | GPT-6 designs proteins that bind in wet-lab tests | 9.05 | SAVE for the week of November 30 |
| 3 | NVIDIA reportedly pauses AI-server shipments to four Southeast Asian countries | 8.70 | SAVE pending direct confirmation |

DeepMind's formally verified quantum-algorithm work, SenseNova-RoboRSI-27B, and OpenAI's claimed matrix-multiplication lower bound were researched but ranked below the cut. DeepMind and RoboRSI remain good evergreen backups. The matrix result needs more expert validation before becoming a definitive video.

## Story 1: Jensen Huang is back, but NVIDIA's governance problem is not over

### WHAT HAPPENED

NVIDIA announced Huang's immediate resignation on November 12 and appointed CFO Colette Kress as interim CEO. The board said it would search internally and externally for a permanent successor.[22]

On November 23, the board unanimously reinstated Huang as president, CEO, and director. NVIDIA said the board had received input from senior levels of the US government and concluded that his return posed no national-security risk.[1]

The reinstatement did not close the independent directors' investigation. NVIDIA also created a National Security and Export Control Committee and began searching for a chief compliance officer who will report to the board's governance committee.[1]

NPR reported that President Trump claimed credit for brokering the return.[21]

### WHY IT MATTERS

The world's central AI-chip supplier reversed its succession process in 11 days. This is bigger than executive gossip. It shows how dependent NVIDIA's market position, partner network, and investor confidence remain on one founder.

The board's reference to US-government input also blurs the boundary between corporate governance and national industrial policy. NVIDIA is not an ordinary technology company when its chips sit at the center of export controls, national-security investigations, and nearly every frontier AI buildout.

### WHAT MOST COVERAGE MISSES

Huang's return did not erase the investigation or the compliance questions. The board added new oversight machinery at the same time it restored him.[1]

Government officials telling a board that they see no national-security risk is not the same as an independent board completing its own investigation. It also does not prove that Huang committed any crime or national-security violation.

The better question is institutional: can NVIDIA show that export control, partner screening, and succession decisions work without depending on one founder or one political intervention?

### VIDEO ANGLE

Tell the story as an 11-day stress test of the company that powers the AI boom. Put two official NVIDIA statements side by side: the November 12 transition notice and the November 23 reinstatement notice.[1][22]

Build the episode around three control systems: the board, the US government, and Huang's personal authority. End with the concrete changes still in motion, including the independent investigation, the new board committee, and the chief compliance officer search.[1]

### HOOK

"NVIDIA replaced Jensen Huang, started searching for a successor, and then brought him back 11 days later after input from senior US officials. The comeback is official. The investigation is still open."[1][22]

### 3 TITLE IDEAS

1. NVIDIA Brought Jensen Back in 11 Days. Who Is Really in Control?
2. Jensen Huang Is Back, but NVIDIA's Investigation Is Not Over
3. The US Government Helped Reverse NVIDIA's CEO Decision

### PRIMARY SOURCE

NVIDIA's November 12 transition notice.[22]
https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition

NVIDIA's November 23 reinstatement notice.[1]
https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director

### HIGH-QUALITY SECONDARY SOURCE

NPR on Huang's return and Trump's public claim of involvement.[21]
https://www.npr.org/2026/11/23/nx-s1-6050910/nvidias-jensen-huang-trump

### SOURCE QUALITY

HIGH for the resignation, reinstatement, government input acknowledged by the board, continuing investigation, and new oversight structures.[1][22]

MEDIUM for the precise political pressure behind the reversal. Trump claimed credit, but the complete private communications are not public.[21]

### VIRAL POTENTIAL

10/10

### EVERGREEN VALUE

8/10

### ACTION

MAKE TODAY. The strongest video is about founder dependence and corporate control, not the affair allegations.

## Story 2: GPT-6 designed proteins that worked in the lab, but the pipeline was not end to end

### WHAT HAPPENED

OpenAI published a November 24 preprint reporting that GPT-6-family models can design protein structures and sequences through reasoning and general-purpose code. The wet-lab campaign used a pre-release version of GPT-6.2 and was conducted with Onava AI.[6][7]

In the headline minibinder experiment, 35 of 322 designs bound their intended targets, a 10.9% hit rate, with at least one hit against each of five targets.[8]

The antibody-redesign experiments reported higher retention rates: 128 of 182 redesigned VHH fragments and 179 of 272 therapeutic-antibody fragments retained binding.[8]

The pipeline was hybrid. Specialized tools supplied amino-acid sequences for part of the campaign and filtered candidates before laboratory testing. OpenAI says the results do not establish zero-shot, end-to-end de novo minibinder design without specialized models.[6][8]

### WHY IT MATTERS

A general model can now move between biological knowledge, geometry, coding, and natural-language constraints inside one workflow. That could make protein design easier to redirect when a scientist changes the target, shape, binding site, or experimental constraint.[6][7]

The wet-lab step matters more than a benchmark win. Some designs were physically made and bound the intended targets. That does not make them medicines, but it moves the claim beyond in-silico scoring.[7][8]

### WHAT MOST COVERAGE MISSES

"GPT designed working proteins" hides the rest of the pipeline. Specialized models still handled sequence generation in one experiment and candidate filtering across the campaign.[6][8]

Binding is an early gate. The reported experiments do not establish specificity in a living system, therapeutic activity, stability, safety, manufacturability, or clinical efficacy.[8]

The general model also remains weak at whole-chain structure prediction compared with a specialized system. OpenAI's internal model reached a mean TM-score of 0.38 in the reported comparison, versus 0.93 for ESMFold2.[8]

The study is a company preprint with a partner laboratory, not an independent replication or peer-reviewed validation.[7][8]

### VIDEO ANGLE

Build the video around the real pipeline rather than the slogan:

1. natural-language objective
2. GPT reasoning and code
3. specialized sequence or filtering tools
4. candidate selection
5. wet-lab binding test
6. the much longer path from binding to a drug

The episode should ask which part of protein design became general-purpose and which parts still require specialized models and experimental scientists.

### HOOK

"OpenAI made 322 small proteins from GPT-6.2 designs. Thirty-five bound their targets in the lab. The catch is that GPT did not run the whole pipeline alone."[6][8]

### 3 TITLE IDEAS

1. GPT-6 Designed Proteins That Worked in the Lab. Here Is the Catch
2. OpenAI's New Science Claim Passed a Wet-Lab Test
3. Can One General AI Replace Specialized Protein Models?

### PRIMARY SOURCE

OpenAI's research announcement.[6]
https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/

OpenAI and Onava AI preprint.[7]
https://cdn.openai.com/pdf/gpt-6-a-universal-foundation-model-for-protein-biology.pdf

### HIGH-QUALITY SECONDARY SOURCE

MLQ's source-checked account preserves the hit counts, hybrid-pipeline caveat, and structure-prediction weakness.[8]
https://mlq.ai/news/openai-says-its-gpt-6-models-designed-working-proteins-with-reasoning-and-code-alone/

### SOURCE QUALITY

HIGH for the released preprint, disclosed experimental design, and reported counts.[6][7]

MEDIUM for broad biological significance because the work is not independently replicated or peer reviewed, and several headline results use an unreleased internal model.[7][8]

### VIRAL POTENTIAL

9/10

### EVERGREEN VALUE

10/10

### ACTION

SAVE for the week of November 30. Before script lock, ask a protein-design researcher to review the comparison with RFdiffusion, the filtering pipeline, and what the binding assays do and do not prove.

## Story 3: the new US chip rule is reportedly stopping servers before licenses even exist

### WHAT HAPPENED

The Financial Times reported on November 26 that NVIDIA told manufacturing partners to stop shipping servers containing its chips to Malaysia, Singapore, Thailand, and Indonesia. Reuters relayed the report and said Dell and Supermicro had told customers that NVIDIA would not allow the orders to ship.[18][19]

The duration is unknown. The report says the pause may be temporary while NVIDIA and its partners work out how to comply with new US export controls. NVIDIA, Dell, and Supermicro had not publicly confirmed the instruction when Reuters sought comment.[18][19]

The policy underneath the report is confirmed. A Commerce Department interim final rule published on November 19 adds restrictions for overseas data centers that remotely supply significant compute to companies headquartered in Country Group D:5 or Macau.[5]

### WHY IT MATTERS

This is the operational consequence of moving AI export controls from boxes of GPUs to access to compute. A rule aimed at preventing diversion can interrupt ordinary server deliveries while vendors, assemblers, cloud providers, and customers determine who needs a license.

The four countries are major regional data-center markets. Even a temporary pause can delay financing, construction, and customer capacity while compliance teams trace the ultimate user of the compute.

### WHAT MOST COVERAGE MISSES

The shipment pause is reported, not officially announced by NVIDIA. The correct wording is "NVIDIA reportedly told partners to pause shipments," not "the United States banned NVIDIA servers in Southeast Asia."[18][19]

The published rule and the reported pause are not identical. The legal rule defines items, destinations, end users, compute thresholds, and exceptions; the report describes how one company may be reacting while it works through those requirements.[5][18]

Brazil appears in the new destination controls, but the reported NVIDIA pause names only Malaysia, Singapore, Thailand, and Indonesia.[5][18]

### VIDEO ANGLE

Follow one AI server through five gates: NVIDIA chip, server assembler, destination data center, cloud customer, and final model developer. Show where the new rule asks for knowledge that the seller may not have.

The episode should distinguish three things on screen: confirmed legal text, reported company action, and unresolved implementation guidance.

### HOOK

"The US wrote a rule to stop China renting restricted AI compute through third countries. One week later, NVIDIA reportedly stopped server shipments to four Southeast Asian markets while everyone worked out how to comply."[5][18]

### 3 TITLE IDEAS

1. The New AI Chip Rule Is Already Stopping Servers
2. NVIDIA Reportedly Paused Shipments Across Southeast Asia. Here Is Why
3. AI Export Controls Just Moved From Chips to Cloud Customers

### PRIMARY SOURCE

US Commerce Department rule published in the Federal Register.[5]
https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors

No NVIDIA statement confirming the reported pause was located at the cutoff.

### HIGH-QUALITY SECONDARY SOURCE

Reuters account republished by Investing.com.[18]
https://investing.com/news/stock-market-news/nvidia-halts-server-shipments-southeast-asia-ft-reports-5052112

Business Times version of the Reuters report.[19]
https://businesstimes.com.sg/international/global/nvidia-halts-chip-shipments-4-countries-south-east-asia-including-singapore-ft

### SOURCE QUALITY

HIGH for the legal rule and its publication date.[5]

MEDIUM for the shipment pause because it rests on the Financial Times' unnamed sources, Reuters could not independently verify it, and the named companies had not confirmed it.[18][19]

### VIRAL POTENTIAL

9/10

### EVERGREEN VALUE

8/10

### ACTION

SAVE pending direct confirmation, implementation guidance, or evidence that delayed orders are materially affecting customers. A careful breaking-news short can run now if every reference to the pause remains attributed.

## Three parent-video scripts designed for ten reels

Each parent video has a fresh claim or reversal roughly every 60 to 90 seconds. Every section can stand alone as a reel with its own setup, evidence, and payoff.

### Script 1: NVIDIA's 11-day CEO reversal

BEST TOPIC/WINDOW: Huang's reinstatement and NVIDIA governance, publish November 28 or 29.

GPT-5.6 SOL EDITORIAL SCORE: 9.5/10.

PARENT VIDEO: approximately 13 to 15 minutes.

THESIS: Huang's return solved NVIDIA's immediate leadership vacuum but exposed how much the company depends on one founder and on government trust.[1][22]

1. 00:00, "NVIDIA replaced Jensen Huang, then brought him back 11 days later." Put the two official notices on screen.[1][22]
2. 01:10, "The board had already started a permanent CEO search." Explain what had to be reversed.[22]
3. 02:25, "Senior US officials entered the board's decision." Use NVIDIA's own wording, not anonymous motive claims.[1]
4. 03:40, "Trump says he brokered the comeback." Attribute the claim and separate it from the board's public account.[21]
5. 04:55, "The investigation did not disappear." Show the continuing independent-director process.[1]
6. 06:10, "NVIDIA created a national-security committee while restoring Huang." Explain the board-level control change.[1]
7. 07:25, "A new compliance chief will report to the board." Turn the personnel detail into an accountability question.[1]
8. 08:40, "The market depends on a person as much as a product roadmap." Map NVIDIA's role across chips, CUDA, investments, and AI infrastructure.
9. 10:00, "Government reassurance is not the same as a completed investigation." Keep the evidentiary line clear.
10. 11:30, "The next test is whether NVIDIA can function without a rescue." Close on succession, compliance, and export-control decisions.

Ten-reel plan: reels 1 to 4 tell the reversal; reels 5 to 7 cover the unresolved oversight; reels 8 to 10 explain founder dependence and what to watch next.

### Script 2: GPT-6's wet-lab protein test

BEST TOPIC/WINDOW: OpenAI protein design, week of November 30 after one outside expert review.

GPT-5.6 SOL EDITORIAL SCORE: 9.2/10.

PARENT VIDEO: approximately 14 to 16 minutes.

THESIS: A general model produced protein designs that survived a physical binding test, but specialized models and scientists still carried essential parts of the pipeline.[6][7][8]

1. 00:00, "OpenAI built 322 GPT-designed proteins. Thirty-five bound." Start with the wet-lab result.[8]
2. 01:15, "Binding is the first gate, not a medicine." Define what the assay proves and what it leaves open.
3. 02:30, "GPT designed shapes through reasoning and code." Show the general-model workflow.[6][7]
4. 03:45, "A specialized model supplied sequences for part of the campaign." Reveal the first hidden handoff.[6][8]
5. 05:00, "Other specialist tools filtered candidates before the lab." Reveal the second handoff.[6]
6. 06:20, "Every one of five targets produced at least one hit." Explain why breadth matters more than one lucky target.[7][8]
7. 07:40, "Antibody redesign retained binding far more often." Compare the redesign task with true de novo generation.[8]
8. 09:00, "Whole-protein structure prediction is still weak." Put 0.38 beside ESMFold2's 0.93 and explain the metric cautiously.[8]
9. 10:25, "The best benchmark model is not public." Separate GPT-6.2 lab work from the unnamed internal model used in some comparisons.[7][8]
10. 12:00, "The breakthrough is a programmable interface to a hybrid lab." Close on how scientists may change constraints without retraining every tool.[6][7]

Ten-reel plan: reels 1 to 3 carry the result; reels 4 to 6 expose the hybrid pipeline; reels 7 to 10 cover the stronger redesign results, weak spots, and realistic scientific value.

### Script 3: when export controls stop the server rack

BEST TOPIC/WINDOW: remote-compute controls and the reported NVIDIA pause, week of December 7 after confirmation or license guidance.

GPT-5.6 SOL EDITORIAL SCORE: 8.8/10.

PARENT VIDEO: approximately 12 to 14 minutes.

THESIS: AI export controls now follow the final user of compute, and the first reported consequence is a regional server pause before companies know how the licensing process will work.[5][18][19]

1. 00:00, "Four countries reportedly stopped receiving NVIDIA AI servers." Keep "reportedly" on screen.[18]
2. 01:05, "The chips were not necessarily going to China." Separate destination from final compute user.[5]
3. 02:15, "The new rule follows rented compute." Draw the cloud-access route the government is trying to close.[5]
4. 03:25, "Dell and Supermicro sit between the chip and the customer." Explain why assemblers become enforcement points.[18][19]
5. 04:35, "No one has said how long the pause lasts." Preserve the main unknown.[18]
6. 05:45, "The legal rule is confirmed; NVIDIA's instruction is not." Split the evidence into two columns.[5][18]
7. 06:55, "Brazil is in the rule but not in the reported pause." Show why policy scope and company action differ.[5][18]
8. 08:05, "A data center must know who ultimately uses its compute." Explain the compliance burden without claiming every customer is covered.[5]
9. 09:20, "A temporary pause can freeze financing before it freezes chips." Trace the effect on orders, construction, and cloud capacity as a risk, not a confirmed outcome.
10. 10:40, "The next AI-chip battlefield is customer identity." Close on licenses, access logs, and direct company confirmation.

Ten-reel plan: reels 1 to 4 explain the event and supply chain; reels 5 to 7 separate confirmed law from reported action; reels 8 to 10 cover compliance, economic risk, and the evidence to watch.

## Verification notes

- The last-24-hour sweep covered OpenAI, Anthropic, Google DeepMind, Meta AI, NVIDIA, Microsoft AI, open models, coding agents, robotics, multimodal systems, infrastructure, research, and policy.
- No strong Meta or Microsoft primary release from the strict 24-hour window displaced the selected weekly stories.
- Story 1 uses NVIDIA's two official notices and does not treat political involvement as proof of criminal conduct.
- Story 2 keeps OpenAI's own end-to-end limitation and does not equate binding with a drug.
- Story 3 labels the shipment pause as reported and keeps it separate from the published legal rule.
- Useful retrieved excerpts are saved at [[evidence/2026-11-28-source-extracts]].

## Sources

[1] https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director — NVIDIA Board Reinstates Jensen Huang
    > "NVIDIA (NASDAQ: NVDA) today announced that effective immediately, Jensen Huang has been reinstated as President and Chief Executive Officer and as a member of the Board."
[5] https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors — Federal Register: Addressing Remote Access to Advanced Semiconductors
    > "First, this rule establishes new restrictions which will apply for exports, reexports, or transfers (in-country) to overseas data centers that remotely supply significant volumes of compute to companies headquartered in Country Group D:5 or Macau."
[6] https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities — OpenAI: GPT-6 protein-design capabilities
    > "Our results therefore do not yet establish that our models can generate de novo minibinders end-to-end in a zero-shot setting without help from specialized models."
[7] https://cdn.openai.com/pdf/gpt-6-a-universal-foundation-model-for-protein-biology.pdf — GPT-6 as a Universal Foundation Model for Protein Biology
    > "We experimentally evaluated a pre-release version of GPT-6.2 on de novo backbone generation and inverse folding."
[8] https://mlq.ai/news/openai-says-its-gpt-6-models-designed-working-proteins-with-reasoning-and-code-alone — MLQ: GPT-6 protein-design results and limits
    > "Of 322 designs tested, 35 bound, a hit rate of 10.9%: 18 hits on IL-17A, eight on VEGF-A, five on PD-L1, three on IL-7Rα and one on TrkA."
[18] https://investing.com/news/stock-market-news/nvidia-halts-server-shipments-southeast-asia-ft-reports-5052112 — Reuters: Nvidia halts server shipments to four Southeast Asian countries, FT reports
    > "Nvidia has told manufacturing partners to stop shipping servers containing its chips to Malaysia, Singapore, Thailand and Indonesia, the Financial Times reported on Thursday."
[19] https://businesstimes.com.sg/international/global/nvidia-halts-chip-shipments-4-countries-south-east-asia-including-singapore-ft — Business Times: Nvidia halts chip shipments to four Southeast Asian countries
    > "Nvidia has told manufacturing partners to stop shipping servers containing its chips to Malaysia, Singapore, Thailand and Indonesia, the Financial Times reported on Thursday."
[21] https://www.npr.org/2026/11/23/nx-s1-6050910/nvidias-jensen-huang-trump — NPR: Trump claims credit as Jensen Huang returns to Nvidia
    > "Nvidia reinstated Jensen Huang as CEO of the world's largest chipmaker on Monday, sending the company's stock soaring as President Trump claimed credit for brokering his close ally's return."
[22] https://nvidianews.nvidia.com/news/nvidia-announces-ceo-transition — NVIDIA Announces CEO Transition
    > "NVIDIA (NASDAQ: NVDA) Board of Directors announced today that Jensen Huang has resigned as President, Chief Executive Officer, and a member of the Board, effective immediately."
