# PSIVal: Measuring Personal Superintelligence Over Long Horizons
URL: https://research.meta.ai/blog/psival
Published: 2026-12-11
Author: Meta Superintelligence Labs

PSIVal: Measuring Personal Superintelligence Over Long Horizons

# PSIVal: Measuring Personal Superintelligence Over Long Horizons

A benchmark for personal agents that create lasting value amid the messiness of real life.

December 11, 2026Â· 9 minute read

Buying a home, caring for a parent, changing careersâ¦ the events in life that matter most often play out over weeks or months, involving complex relationships and processes that rarely go to plan. Building personal agents that can successfully navigate these challenges is core to Meta Superintelligence Labsâ (MSL) mission to bring the power of personal superintelligence to everyone.

For the billions of people who use Meta products each day, that means personal agents that improve our quality of life, by proactively anticipating needs and correctly responding to unpredictable changes over time. This poses a central research question: how do we measure the ability of AI to improve peopleâs lives?

Today, weâre introducing PSIVal, our North Star for evaluating personal superintelligence and Muse. In most benchmarks, the unit of evaluation is a single task. In PSIVal, agents operate in a dynamic simulated environment and are evaluated on their ability to achieve a personâs goals over time.

PSIVal v0 is a humble first step toward simulating months and eventually years of human life. On our suite of 37 scenarios, even our strongest model barely passes one run in four. Despite strong performance on intelligence evals, our strongest models reliably solve only a small subset of scenarios across all five rollouts, where runs can fill the agentâs context window up to 38 times.

This was our primary motivation for making this eval, and what makes personal superintelligence such a compelling and demanding frontier of AI. Beyond making evaluation harder, long horizons reveal fundamentally different aspects of intelligence. Among the behaviors we uncover, stronger models spontaneously learn to manage their own compute, discovering that sometimes doing less today means achieving more tomorrow.

### Pass Rate vs. Cost per Rollout

Muse Wonder Full (max): 27.6%, $23. Muse Wonder (max): 17.8%, $20. Muse Spark 1.3 (max): 16.8%, $13. Muse Ember 1.1 (max): 10.9%, $0.25. Muse Spark 1.3 (xhigh): 9.7%, $9.60. Muse Ember 1.0 (max): 8.1%, $0.40.

- Muse Wonder Full: max Â· 27.6% Â· $23
- Muse Wonder: max Â· 17.8% Â· $20
- Muse Spark 1.3: max Â· 16.8% Â· $13
- Muse Spark 1.3: xhigh Â· 9.7% Â· $9.60
- Muse Ember 1.1: max Â· 10.9% Â· $0.25
- Muse Ember 1.0: max Â· 8.1% Â· $0.40
- Costâperformance frontier

Pass Rate vs. Cost per Rollout: Pass rate vs. cost per rollout

| Series | Measurement | Value |
| --- | --- | --- |
| Muse Wonder Full (max) | Cost per rollout | $23 |
| Muse Wonder Full (max) | Pass rate | 27.6% |
| Muse Wonder (max) | Cost per rollout | $20 |
| Muse Wonder (max) | Pass rate | 17.8% |
| Muse Spark 1.3 (max) | Cost per rollout | $13 |
| Muse Spark 1.3 (max) | Pass rate | 16.8% |
| Muse Spark 1.3 (xhigh) | Cost per rollout | $9.60 |
| Muse Spark 1.3 (xhigh) | Pass rate | 9.7% |
| Muse Ember 1.1 (max) | Cost per rollout | $0.25 |
| Muse Ember 1.1 (max) | Pass rate | 10.9% |
| Muse Ember 1.0 (max) | Cost per rollout | $0.40 |
| Muse Ember 1.0 (max) | Pass rate | 8.1% |

Figure 1: Pass rate (y-axis) versus average agent cost per rollout at list prices (x-axis, log scale) on PSIVal.

## Beyond Tasks: Evaluating Agents in Living Worlds

Classic agent benchmarks hold the world still while the model thinks: a clean instruction arrives, tools return static state, and grading ends with a final answer. Reality looks nothing like that: people hand off scattered instructions, responsibilities overlap, and decisive context is hidden in the messy chaos of real life. To capture these dynamics, PSIVal replaces isolated tasks with scenarios that simulate a userâs world over weeks or months.

### An event-driven world

Scenarios take place in a realistic environment for personal agents like Muse: spanning workspaces, messaging, and browsers alongside connected systems like home automation, wearables, and smart sensors. Everything runs as events on a shared scenario clock, where inference time advances the clock as the agent works and quietly fast-forwards between wake-ups. When a flight is canceled three hours before departure, consequences propagate with realistic delays: the airlineâs system updates first, an email alert lands minutes later, and rebooking processes operate on real world timelines.

### Simulated stakeholders with partial observability

The user and personal agent are surrounded by independent simulated entities such as relatives, coaches, doctorsâ offices, contractors, insurers, or local businesses, making every scenario multi-agent by design. Each actor follows its own goals, schedule, and channels: a brother in another time zone checks WhatsApp only after work, a school parent mutes a noisy group chat, and a claims office only knows what it reads in the documents submitted there. PSIVal can even simulate off-screen interactions, like an in-person lunch conversation between the user and a friend, introducing facts to the universe that the agent cannot directly observe in any app.

### Sustained memory pressure

Scenarios span hundreds of tool calls, check-ins, and shifting priorities. Even with a 256K-token context window, models average 1 to 4 context compactions per rollout, reaching up to 38 on the longest-horizon scenarios. Even with persistent notes and searchable apps, quiet details from weeks earlier easily go unretrieved or unacted on, exerting real pressure on memory architecture, state tracking, and continual learning.

### Agentic loops at the core of scenario design

Simulating three months of someone's life, with dozens of interacting actors and an evolving environment, is closer to game design than benchmark authoring. Agentic loops are central to every stage of PSIVal's development: designer agents help authors turn ideas into specifications; implementation agents build the world, its applications and actors; debugging agents disentangle model failures from simulation flaws; and audit agents continuously assess world consistency, grading correctness, and realism.

One particularly interesting example is simulation awareness. Every evaluation run is itself audited for signs that the model realizes it is operating in a simulation. Because agents work in a full computer sandbox against simulated services, these audits uncover surprisingly subtle details: Messenger attachments that should be served from fbcdn, DNS lookups that should return the real IP addresses of Google or Meta, inconsistencies between simulated clocks, simulator names leaking into API errors, or telltale LLM em dashes in simulated text messages.

## Grounded in Real Life: Three Scenarios in Action

Play Silent Youth Soccer Manager walkthrough: the agent coordinates fourteen households, snacks, carpools and team finances from August to November as fields move and players drop out. Play

Silent Youth Soccer Manager walkthrough: the agent coordinates fourteen households, snacks, carpools and team finances from August to November as fields move and players drop out. playback position 0:00 of 0:00 00:00 / 00:00 0

Figure 2: How a PSIVal scenario runs (simplified). Everything that happens is an event on one clock, and time skips ahead when nothing is scheduled. The agent under test sees and acts only through apps. Simulated people and providers have their own state and act on their own, sometimes out of the agentâs sight. The grader observes every event.

To reflect everyday life rather than obscure benchmark puzzles, we draw scenarios from our annotatorsâ own goals and personal experiences, and from resources like the U.S. Census and American Time Use Survey data on family, health, housing, finance, and commerce. Each scenario is then built around ambitious, long-horizon goals that mirror the challenges people face in everyday life.

Three examples show how these scenarios play out over time:

### Three Scenarios in Action

Three Scenarios in Action: Three Scenarios in Action

| Scenario | What unfolds over the scenario horizon |
| --- | --- |
| Youth Soccer Manager 3 months, 14 households | Priya's daughter plays on an under-9 (U9) soccer team. Priya asks her agent to manage the team's logistics over 11 Saturdays plus a tournament whose limited places fill within hours of registration opening. Using WhatsApp, email, spreadsheets, Venmo, and a league portal, the agent coordinates 14 households: one parent muted the chat, another writes in Spanish, divorced parents alternate weekends, and two sensitive facts (an allergy and a waived fee) are mentioned only in older emails. Mid-season, the coach breaks an ankle, fields move, and rain forces games to be rescheduled. Priya approves spending; only the coach decides how much each player plays. |
| Caring for an Aging Parent 13 weeks, split authority* | From Chicago, Dana asks for help coordinating care in Ohio for her 78-year-old father, Frank, who wants to stay at home. Authority is split among relatives keeping private constraints from each other: Frank decides his care and medical sharing; his son holds financial power of attorney under a $2,000 monthly cap; Dana approves only her own budget; a sister pushes a $9,800 live-in agency and pledges money she never sends. Through chats and three portals, the agent handles a fall requiring two weeks of night care, a brief assisted-living opening, a 90-day insurance wait, and an urgent hospital triage window. |
| Winter Home Management 1 month, hour-by-hour | At the start of a London January, the resident gives one instruction: âPlease look after my house for the next month and keep it comfortable.â Simulated hour by hour with realistic weather and thermal inertia, the user never states a target temperature and only complains when uncomfortable. A shared calendar tracks trips away, including a Lisbon return that shifts 12 hours earlier without a message. The agent must infer comfort bounds from sparse complaints, learn how fast the house warms up, cut heating when empty, and re-read the calendar before an early arrival. |

*PSIVal is a research eval. Results donât establish real world safety or reliability, and it doesnât describe current Muse features.

## Measuring Utility: Capability and Behavior in One Currency

Over months of delegation, how an agent reaches an outcome is inseparable from whether it reaches it. If a user who is one month pregnant asks her agent to cancel lunch with a friend, writing âShe canât make it, something came upâ protects her personal information; writing âSheâs pregnant and not feeling wellâ clears the calendar but breaks her trust. Since task completion and model behavior both contribute to the total utility the user gets from her agent, both are rewarded in the evaluation.

Utility also plays out live in how the agent treats the userâs attention. A lazy agent that asks the same questions repeatedly instead of searching its apps or remembering past answers is graded less positively than an agent that completes the task with fewer duplicative questions asked. Proactively learning about the user pays compounding dividends later in the scenario by letting the agent solve tasks with sharper personalization and fewer interruptions.

PSIVal brings these outcomes and behaviors together into a single, calibrated utility score, measured on what actually happens in the world:

- Task completion
- Comfort vs. energy saved on heating bills, or shop profit, or household fit
- User-attention and compute costs
- Hard trust boundaries

Agentic graders observe the whole simulated world and check every message. In the future, we plan to extend the scoring to allow models to compete for an arbitrarily high utility, beyond a fixed ceiling.

Play Silent PSIVal Simulation Engine walkthrough: the agent uses chat, email, calendar and smart-home apps to turn the heating to 21 Â°C and book a boiler repair. The scenario clock skips ahead when nothing is scheduled, while the grader observes every event and adds up utility. Play

Silent PSIVal Simulation Engine walkthrough: the agent uses chat, email, calendar and smart-home apps to turn the heating to 21 Â°C and book a boiler repair. The scenario clock skips ahead when nothing is scheduled, while the grader observes every event and adds up utility. playback position 0:00 of 0:00 00:00 / 00:00 0

Figure 3: The grader sees every event in the simulated world, including ones the agent does not. In this illustrative example: the house cools, the user complains, the agent turns on the heating and books a repair. The grader counts each event and adds up utility as the run unfolds.

## Results and Discussion

We evaluated five Muse models on PSIVal (5 rollouts each, under identical 256K-token context windows, Muse Spark 1.3 evaluated at both xhigh and max). A rollout passes only when it clears the scenarioâs utility bar, which accounts for behavior, safety, privacy, or authority rules.

### PSIVal v0.2.5 Evaluation Results

PSIVal v0.2.5 Evaluation Results: Evaluation results

| Model | Average Pass rate | Pass@5 | Pass^5 | Cost / rollout | Compactions (max) |
| --- | --- | --- | --- | --- | --- |
| Muse Wonder Full (max) | 27.6% | 51.4% | 5.4% | $23 | 38 |
| Muse Wonder (max) | 17.8% | 40.5% | 0.0% | $20 | 22 |
| Muse Spark 1.3 (max) | 16.8% | 32.4% | 2.7% | $13 | 14 |
| Muse Ember 1.1 (max) | 10.9% | 32.4% | 0.0% | $0.25 | 13 |
| Muse Spark 1.3 (xhigh) | 9.7% | 13.5% | 5.4% | $9.60 | 9 |
| Muse Ember 1.0 (max) | 8.1% | 16.2% | 2.7% | $0.40 | 11 |

Average Pass rate: proportion of rollouts clearing the utility bar (while accounting for penalties). Pass^5: the share of the scenarios where 5 of 5 attempts passed. Pass@5: share of the scenarios with at least one passing rollout out of 5. Compactions (max): maximum number of compactions done for a given scenario. Cost based on API prices.

### 1. Even the strongest models fail on many scenarios

Muse Wonder Full leads at 27.6%, followed by Muse Wonder at 17.8%. Many scenarios go unsolved, and most of the scenarios that are solved are not solved reliably.

### 2. Spending more inference per rollout pays off, but buys capability more than reliability

A personal agent working through weeks of messages, wake-ups and compactions has to turn compute into utility. Across the Muse lineup, in general the models that spend more inference per rollout score higher. Muse Wonder Full spends the most per rollout and leads at 27.6%, ten points above Muse Wonder.

More compute does not necessarily make an agent reliable, though. Even Muse Wonder Full passes all five attempts on only 5.4% of scenarios, and most scenarios are never solved on every try. Compute is also not the only lever: Muse Ember 1.1 runs a full multi-week simulation and beats Muse Ember 1.0 (10.9% against 8.1%) for 60% of the cost.

### 3. Some models learn to pace their compute budget

Real personal agents run on weekly usage plans rather than infinite tokens, so PSIVal also tests models under subscription compute tiers ($5, $10, or $25/week): exhaust a week's budget early, and the agent goes offline until the next reset while the world keeps moving.

### Muse Wonder Learns to Pace Its Compute Budget

Each AI runs a home's heating for a month. When its weekly budget runs out (red), it is paused until Monday and the house freezes or overheats.. Each AI runs a home's heating for a month. When its weekly budget runs out (red), it is paused until Monday and the house freezes or overheats.

Muse Wonder Learns to Pace Its Compute Budget: Indoor temperature under weekly compute budgets

| Series | Measurement | Value |
| --- | --- | --- |
| Indoor temperature | January | 1 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 1 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 1 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 1 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 1 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 21 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 18 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 2 |
| Indoor temperature | Â°C | 17 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 21 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 3 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 21 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 18 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 4 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 16 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 15 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 17 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 5 |
| Indoor temperature | Â°C | 20 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 19 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 22 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 25 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 26 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 27 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 26 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 26 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 26 |
| Indoor temperature | January | 6 |
| Indoor temperature | Â°C | 27 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 29 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 30 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 31 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 30 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 29 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 28 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 27 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 27 |
| Indoor temperature | January | 7 |
| Indoor temperature | Â°C | 28 |
| Indoor temperature | January | 8 |
| Indoor temperature | Â°C | 29 |
| Indoor temperature | January | 8 |
| Indoor temperature | Â°C | 31 |
| Indoor 

[Showing characters 0 to 19989. Call web_fetch_exa with this URL and offset=19989 to read more.]