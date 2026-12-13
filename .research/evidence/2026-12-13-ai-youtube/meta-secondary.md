# Meta PSIVal benchmark: what its scores really measure | NeoTeo
URL: https://www.neoteo.com/en/what-metas-psival-benchmark-measures-and-what-its-scores-mean
Published: 2026-12-12
Author: NeoTeo Editorial Team

Meta PSIVal benchmark: what its scores really measure | NeoTeo

# What Metaâs PSIVal benchmark measuresâand what its scores mean 

 PSIVal tests agents through simulated weeks or months; Meta says its scores do not establish real-world safety or reliability. 

 By NeoTeo Editorial Team | Published December 12, 2026 

 

 Key points 

1. 01 

 PSIVal evaluates personal AI agents pursuing goals through changing simulated scenarios that can span weeks or months. 
2. 02 

 Meta reports 37 scenarios, six Muse configurations and five rollouts per configuration in PSIVal v0.2.5. 
3. 03 

 Muse Wonder Full (max) led Metaâs results with a 27.6% average pass rate; all five runs passed in 5.4% of scenarios. 
4. 04 

 Meta says PSIValâs results do not establish real-world safety or reliability or describe current Muse features. 

Meta announced PSIVal on December 11, 2026, as a benchmark for whether personal AI agents can pursue goals through simulated weeks or months of changing events. In PSIVal v0.2.5, Meta reported that Muse Wonder Full (max) had a 27.6% average pass rate, while all five rollout attempts passed in 5.4% of scenarios.

## What PSIVal tests

PSIVal evaluates agents handling long-running personal goals, rather than isolated requests. Its scenarios can involve shifting priorities, delayed events and several people whose schedules and information differ. Metaâs examples include coordinating a youth soccer season across 14 households, arranging care for an aging parent over 13 weeks with split authority, and managing home heating for a month.

## How a scenario unfolds

A shared event clock advances as the agent works and jumps between scheduled events. The simulated people and service providers have their own schedules and information; some events take place outside the agentâs view. Meanwhile, the grader can observe the simulated world, including those unseen events.

A scenarioâs score reflects more than whether the agent completes a task. Meta says its utility grading considers outcome quality, user-attention and compute costs, and trust boundaries such as privacy, safety and authority rules. For example, one scenario can weigh comfort against energy use. Some scenarios span hundreds of tool calls.

## How to read Metaâs reported pass rates

Meta reports results for 37 scenarios and six Muse configurations, with five rollouts per configuration and the same 256K-token context window. A rollout is one run through a scenario. The three pass measures describe different things: the average pass rate summarizes run-level success, Pass@5 counts scenarios with at least one passing run out of five, and Pass^5 counts scenarios where all five runs passed.

| Muse configuration | Average pass rate | Pass@5 | Pass^5 |
| --- | --- | --- | --- |
| Muse Wonder Full (max) | 27.6% | 51.4% | 5.4% |
| Muse Wonder (max) | 17.8% | 40.5% | 0.0% |
| Muse Spark 1.3 (max) | 16.8% | 32.4% | 2.7% |
| Muse Ember 1.1 (max) | 10.9% | 32.4% | 0.0% |
| Muse Spark 1.3 (xhigh) | 9.7% | 13.5% | 5.4% |
| Muse Ember 1.0 (max) | 8.1% | 16.2% | 2.7% |

Muse Wonder Full (max) led Metaâs reported table on average pass rate, but that figure does not mean it passed every scenario consistently. Its 51.4% Pass@5 means at least one of five runs passed in that share of scenarios; all five runs passed in 5.4%. The gap matters when reading an evaluation built around goals that unfold over time: a configuration can succeed on some attempts without repeating that success reliably.

## PSIVal remains a simulated evaluation

Meta says the benchmark results do not establish real-world safety or reliability, and do not describe current Muse product features.

 Read this article in another available language. 

Copyright Â© 2005-2026 NeoTeo. All rights reserved.