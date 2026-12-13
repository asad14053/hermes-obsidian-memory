---
tags: [ai-news, youtube-research, reels, morning-brief]
date: 2026-12-13
status: verified
model_review: GPT-5.6 Sol
---

# AI/technology morning research: 2026-12-13

Research cutoff: 07:00 UTC on December 13, 2026. I searched the previous 24 hours first, then widened the window to seven days. The strict window mostly produced follow-up reporting and incremental updates. I did not repeat yesterday's GPT-6.3 Astra, Anthropic Model 7, or AI Hulud picks. The three stories below are the best new production candidates after that continuity check.

The scores are GPT-5.6 Sol editorial judgments, not audience forecasts.

## Editorial ranking

| Rank | Candidate | Viral | Evergreen | Action |
|---|---|---:|---:|---|
| 1 | Meta's own personal-agent benchmark exposes a reliability gap | 9/10 | 10/10 | MAKE TODAY |
| 2 | AMD uses coding agents to port CUDA software to ROCm | 9/10 | 9/10 | MAKE TODAY |
| 3 | Unitree turns robot tasks into SKILL.md files for coding agents | 9/10 | 8/10 | SAVE |

## Story 1: Meta's best personal agent passes one run in four

### WHAT HAPPENED

Meta Superintelligence Labs released PSIVal on December 11. The benchmark places personal agents in 37 simulated situations that unfold over weeks or months, with messaging, browsers, smart-home systems, changing schedules, private information, budgets, and several people who hold different authority.[1][2]

Meta ran five rollouts per scenario under the same 256K-token context window. Muse Wonder Full led with a 27.6% average pass rate, reached at least one success in 51.4% of scenarios, and passed all five attempts in only 5.4%. Its average list-price cost was $23 per rollout.[1][2]

Confirmed: those are Meta's published PSIVal v0.2.5 methods and results.[1]

Not confirmed: that the scores predict how current Muse behaves in a real home, or how OpenAI, Anthropic, or Google agents would compare. Meta says the evaluation does not establish real-world safety or reliability and does not describe current Muse features.[1][2]

### WHY IT MATTERS

Most agent demos ask whether a model can finish one clean task. Personal delegation is different. The agent has to remember old constraints, notice later changes, spend a budget slowly, respect who is allowed to decide, and return to unresolved work after days of simulated time.

PSIVal gives the industry a better target: repeatable judgment over time, not a lucky successful run. If an agent handles medication, money, travel, or family logistics, occasional success is not enough.

### WHAT MOST COVERAGE MISSES

The headline number is not the sharpest one. A 51.4% Pass@5 means the model succeeded at least once in five attempts on roughly half the scenarios. The 5.4% Pass^5 figure means it succeeded every time on only a small share. Reliability is the gap between those two numbers.[1][2]

Meta says the agents usually did not fail because they lacked a fact or missed arithmetic. They acted without authority, waited after approval was already given, spent too early, ignored old messages, or dropped follow-ups.[1]

The benchmark is also held out. That protects it from direct training, but outsiders cannot inspect or run the private scenarios yet. The result is useful evidence about Meta's models on Meta's simulation, not an independent ranking of the agent market.[1]

### VIDEO ANGLE

Build the video around one question: "Would you trust an agent that can succeed once but cannot repeat the success?" Use three PSIVal situations as the spine: youth-soccer coordination, care for an aging parent, and month-long home heating. For each, show how a correct final outcome can still violate privacy, authority, budget, or follow-up requirements.[1]

### HOOK

"Meta gave its best personal AI agent months of simulated responsibility. It passed 27.6% of runs, and it got all five attempts right on only 5.4% of scenarios. The failures were not mostly bad math. They were bad judgment."

### 3 TITLE IDEAS

1. Meta's Best AI Agent Failed Nearly Three Runs in Four
2. The AI Agent Test That Makes One-Shot Demos Look Meaningless
3. Would You Trust an Agent With Three Months of Your Life?

### PRIMARY SOURCE

Meta Superintelligence Labs, "PSIVal: Measuring Personal Superintelligence Over Long Horizons."[1]  
https://research.meta.ai/blog/psival

### HIGH-QUALITY SECONDARY SOURCE

NeoTeo's methods-focused explanation of the metrics and caveats.[2]  
https://www.neoteo.com/en/what-metas-psival-benchmark-measures-and-what-its-scores-mean

### SOURCE QUALITY

HIGH for the benchmark design and Meta-reported scores. MEDIUM for claims about real personal-agent reliability because the scenarios are private simulations and only Meta models have published results.

### VIRAL POTENTIAL

9/10

### EVERGREEN VALUE

10/10

### ACTION

MAKE TODAY. Lead with the repeatability gap, not "AI failed at life." Keep Meta's simulation caveat on screen whenever the scores appear.

## Story 2: AMD pointed coding agents at NVIDIA's software moat

### WHAT HAPPENED

AMD says its MOAT pipeline used Claude Code or Codex to screen, plan, port, review, and validate open-source CUDA projects for HIP and ROCm.[3][4] As of November 30, the project had completed 127 ports that passed their own test suites on AMD GPUs; 105 also passed AMD's wave64, wave32, and Windows gates.[3]

AMD opened 119 upstream pull requests. Maintainers had merged or landed 38, 77 remained open, and four had closed. The effort consumed about 111 million agent tokens and encountered 1,992 failed builds. AMD also reports at least 70 latent bugs across 40 projects, 45 issues against ROCm or AMD GPU libraries, and eight LLVM compiler bugs.[3]

A person chooses which projects enter the pipeline and approves every upstream pull request. The agents work inside an enforced boundary and do not make licensing, adoption, or publication decisions.[3]

Confirmed: the public project records, pull-request links, validation rules, and AMD's dated telemetry support the existence and scope of the effort.[3][5]

Not confirmed: that every port matches hand-tuned CUDA performance, that every unmerged fork is production-ready, or that this removes NVIDIA's wider software advantage. AMD explicitly frames the numbers as functionality and test results, not performance benchmarks.[3]

### WHY IT MATTERS

NVIDIA's advantage includes chip speed, but years of CUDA-only code make switching hardware expensive. Coding agents change the economics of the long tail: hundreds of small, tedious ports become possible if real hardware tests and human review keep bad changes out.

The more interesting result is the workflow. MOAT does not ask one agent to rewrite a repository and declare victory. It separates intake, planning, implementation, review, and hardware validation, then keeps upstream publication under human control.[3]

### WHAT MOST COVERAGE MISSES

"127 ports" does not mean 127 mature upstream projects now offer polished AMD support. Only 38 pull requests had merged or landed at the cutoff.[3][5]

Passing a project's tests proves only what those tests cover on the exact commit tested. It does not prove competitive performance, complete feature parity, or future compatibility. AMD revalidates when the code changes.[3]

The 1,992 failed builds are not an embarrassment to hide. They show the amount of iteration behind the success count. The agents did not remove engineering work; they made repeated failure cheap enough to automate.[3]

### VIDEO ANGLE

Use a funnel: 587 candidates, 179 forks, 127 completed ports, 119 upstream pull requests, 38 merged or landed. Then ask whether coding agents can turn software compatibility from a moat into a queue. Finish with the three walls that remain: maintainer acceptance, performance tuning, and NVIDIA-specific low-level code.[3]

### HOOK

"AMD used Claude Code and Codex to attack the hardest part of NVIDIA's moat: the software. The agents produced 127 working ports, but only 38 reached upstream. That gap tells us what coding agents can automate and what still needs humans."

### 3 TITLE IDEAS

1. AMD Used AI Agents to Attack NVIDIA's CUDA Moat
2. 127 CUDA Ports, 1,992 Failed Builds: What Coding Agents Really Did
3. Can Claude Code Make AMD GPUs Easier to Use?

### PRIMARY SOURCE

AMD ROCm engineering report and public MOAT project records.[3][4]  
https://rocm.blogs.amd.com/software-tools-optimization/moat-agent-ports/README.html  
https://github.com/AMD-Ecosystem/moat

### HIGH-QUALITY SECONDARY SOURCE

Phoronix coverage, with the same dated port and pull-request counts.[5]  
https://phoronix.com/news/AMD-MOAT-AI-Porting-CUDA-Code

### SOURCE QUALITY

HIGH for the repository, linked pull requests, workflow, and AMD-reported telemetry. MEDIUM for broad claims about weakening CUDA because no independent performance comparison was published.

### VIRAL POTENTIAL

9/10

### EVERGREEN VALUE

9/10

### ACTION

MAKE TODAY. The strongest version is about the agent workflow and the 127-to-38 funnel, not "CUDA is dead."

## Story 3: Unitree made SKILL.md a robot-control interface

### WHAT HAPPENED

Unitree's new RobotSkills repository packages a physical task as a `SKILL.md` instruction file plus bounded tools for cameras, movement, grippers, and recovery. Unitree says agents such as Codex or Claude Code can use the files to operate its R1-D, R1-7a, and G1-D robots without collecting data or training a new model for each task.[6][7]

At the cutoff, the live README listed 17 skills across 15 task types, including navigation, painting, board games, sandwich making, sorting, cleaning, shirt folding, and household chores. The repository is Apache 2.0.[6]

Confirmed: the code, skill files, safety notes, and demo videos are public.[6][7]

Not confirmed: repeatable success rates, completion times, safe unattended operation, or generalization to a new room. Unitree says six R1-D household skills still await end-to-end hardware validation. The demos are accelerated, and some model and network waiting time is removed.[6][8]

### WHY IT MATTERS

The agent-skills pattern has moved from software into physical machines. A general model can stay at the level of looking, deciding, and calling constrained tools while robot-specific code handles movement.

That could make robot development more modular. A better model may improve several tasks without retraining a robot policy, while a new task can begin as an inspectable procedure rather than a large demonstration dataset.

### WHAT MOST COVERAGE MISSES

These are written procedures, not proof that the robot learned a general household skill. Unitree's own convention says the shipped calibration is only a starting point and must be redone for every new robot or site.[7]

A `SKILL.md` can constrain a model, but physical execution still depends on camera placement, coordinate frames, object dimensions, gripper limits, latency, and an operator with an emergency stop. The README warns that moving robots can injure people or damage equipment.[6][7]

The rapid growth of the skill count is therefore easy to misread. Publishing 17 procedures is not the same as measuring 17 reliable capabilities.

### VIDEO ANGLE

Show one Unitree skill folder beside one coding-agent skill folder. Trace the chain from written instruction to bounded tool call to robot motion. Then separate three claims on screen: "published procedure," "successful demo," and "repeatable validated capability."

### HOOK

"Unitree just gave Claude Code and Codex a body. A robot task now starts with the same file agents already read for software work: SKILL.md. But six of the household skills are still waiting for full hardware validation."

### 3 TITLE IDEAS

1. Claude Code Can Now Run a Humanoid Robot Through SKILL.md
2. Unitree Turned Robot Chores Into Agent Skills
3. No Robot Training? What Unitree's RobotSkills Actually Prove

### PRIMARY SOURCE

Unitree RobotSkills README and skill conventions.[6][7]  
https://github.com/unitreerobotics/unitree_robotskills

### HIGH-QUALITY SECONDARY SOURCE

Robrief's source-checked analysis of the procedures, calibration burden, and pending validation.[8]  
https://robrief.com/en/articles/unitree-robotskills-agent-skills-hand-measured-not-trained

### SOURCE QUALITY

HIGH for the repository contents, current skill count, license, safety language, and published caveats. LOW to MEDIUM for reliability because Unitree reports no repeated-run success rates and six household skills still await end-to-end validation.

### VIRAL POTENTIAL

9/10

### EVERGREEN VALUE

8/10

### ACTION

SAVE for the week of December 21, or make sooner only if the video clearly distinguishes an open developer framework from a finished household robot. A hands-on reproduction would raise this to MAKE TODAY.

## Three parent-video scripts designed for ten reels

Each outline has a new reveal, contradiction, or evidence check every 60 to 90 seconds. Each numbered beat can stand alone as a reel with its own opening line.

### Script 1: Your agent succeeded once. Would you trust it for three months?

BEST TOPIC/WEEK: Meta PSIVal, publish December 13 to 15 while the benchmark is new.

GPT-5.6 SOL EDITORIAL SCORE: 9.5/10.

PARENT VIDEO: 13 to 15 minutes.

THESIS: Personal agents should be judged by repeatable judgment across changing weeks, not by whether one run eventually finishes one task.[1][2]

1. 00:00, "Meta's best personal agent failed nearly three runs in four." Put 27.6% on screen, then immediately label it a simulation.[1]
2. 01:10, "The more worrying number is 5.4%." Explain why passing all five attempts is different from succeeding once.[1][2]
3. 02:20, "A three-month soccer season is not one task." Walk through the 14-household scenario, including schedule changes and hidden constraints.[1]
4. 03:35, "The agent can finish the job and still violate trust." Show privacy and authority as part of the score.[1]
5. 04:50, "The models usually knew the facts." Shift the story from intelligence to judgment and follow-through.[1]
6. 06:05, "Long context did not solve memory." Explain hundreds of tool calls and up to 38 context compactions.[1]
7. 07:20, "More compute bought capability, not dependable behavior." Compare average pass rate with Pass^5.[1]
8. 08:35, "The benchmark itself is private." Explain why held-out evaluation helps and why outside reproducibility still matters.[1]
9. 09:50, "This does not prove your current assistant fails 72% of life." Put Meta's own caveat on screen.[1][2]
10. 11:05, "Before an agent touches money or care, run the same task five times." End with a practical reliability checklist: repeatability, authority, privacy, budget, and follow-up.

TEN-REEL CUT: reels 1 to 3 explain the score and scenarios; reels 4 to 7 cover trust, judgment, memory, and compute; reels 8 to 10 cover evidence limits and a viewer checklist.

### Script 2: The coding-agent factory aimed at CUDA

BEST TOPIC/WEEK: AMD MOAT, publish December 14 to 18. The topic remains timely if a major upstream merge lands later.

GPT-5.6 SOL EDITORIAL SCORE: 9.3/10.

PARENT VIDEO: 12 to 14 minutes.

THESIS: Coding agents can make large batches of compatibility work economical, but tests, maintainers, and hardware performance still decide whether a port matters.[3][5]

1. 00:00, "AMD pointed coding agents at NVIDIA's real moat: CUDA software." Introduce MOAT without declaring the moat broken.[3]
2. 01:05, "Start with the funnel, not 127." Show 587 candidates, 179 forks, 127 completed ports, 119 pull requests, and 38 merged or landed.[3]
3. 02:15, "One agent did not do all of this." Explain intake, planner, porter, reviewer, and validator roles.[3]
4. 03:25, "A compile is not evidence." Show the wave64, wave32, and Windows hardware gates.[3]
5. 04:35, "The agents failed 1,992 builds." Reframe failure as the iteration budget that automation makes affordable.[3]
6. 05:45, "The second GPU architecture exposed bugs that CUDA had hidden." Use the hard-coded 32-lane assumption and the reported latent-bug count.[3]
7. 06:55, "Humans still hold the keys." Explain licensing, project adoption, upstream approval, and maintainer replies.[3]
8. 08:05, "Passing tests is not winning a benchmark." Separate correctness checks from speed and hand tuning.[3]
9. 09:15, "Only 38 changes had reached upstream." Explain why maintainer trust and ongoing CI matter more than a fork count.[3][5]
10. 10:30, "Agents do not erase the moat; they lower the cost of digging." Close with what to watch next: merges, ROCm CI, performance, and maintenance after upstream changes.

TEN-REEL CUT: reels 1 to 3 cover strategy and pipeline; reels 4 to 6 cover validation and failure; reels 7 to 10 cover human control, limits, and the NVIDIA question.

### Script 3: When a coding-agent skill moves a robot arm

BEST TOPIC/WEEK: Unitree RobotSkills, publish the week of December 21 after checking the live repository for new validation results. Move earlier if an independent reproduction appears.

GPT-5.6 SOL EDITORIAL SCORE: 8.9/10 now; 9.5/10 with a reproducible hardware test.

PARENT VIDEO: 13 to 15 minutes.

THESIS: RobotSkills is a practical interface between general agents and constrained robot tools, but a published procedure is not the same thing as a reliable learned capability.[6][7][8]

1. 00:00, "Claude Code and Codex can now read a file and move a Unitree robot." Show SKILL.md beside a robot demo.[6]
2. 01:10, "The model is not sending raw motor currents." Trace instruction, perception tool, bounded action tool, and robot controller.[7]
3. 02:20, "A skill is a procedure plus tools." Open the folder structure and show where calibration and safety live.[6][7]
4. 03:30, "Seventeen skills does not mean seventeen learned abilities." Separate a written recipe from a trained robot policy.[6]
5. 04:40, "No new model training is the point." Explain why changing instructions can be cheaper than collecting demonstrations.[6]
6. 05:50, "The room still has to match the measurements." Show why each new robot or site needs recalibration.[7]
7. 07:00, "The videos remove some waiting time." Discuss agent latency and why an accelerated demo cannot establish completion speed.[6][8]
8. 08:10, "Six household skills still await end-to-end validation." Keep the repository's own caveat visible.[6][8]
9. 09:20, "Software mistakes become physical motion." Explain bounded tools, run records, supervision, and the emergency stop.[6][7]
10. 10:35, "The right test is ten uncut runs in a new room." End with a reproduction protocol: fixed success rule, failures shown, timing, interventions, calibration changes, and safety stops.

TEN-REEL CUT: reels 1 to 3 explain the architecture; reels 4 to 6 separate procedures from learned capabilities; reels 7 to 10 examine latency, validation, safety, and the test that would change the verdict.

## Verification notes

- The first search pass covered the previous 24 hours across the named labs, agents, coding, robotics, open models, infrastructure, research, and policy. The shortlist then widened to seven days as requested.
- Yesterday's GPT-6.3 Astra, Anthropic Model 7, and AI Hulud recommendations were excluded to avoid repetition.
- Meta's figures are presented as Meta-reported simulation results, not real-world failure rates.[1][2]
- AMD's port count is kept separate from upstream acceptance and performance.[3][5]
- Unitree's live raw README was checked at the cutoff because cached search copies disagreed on whether the repository held 9, 17, or 18 skills. The current source listed 17; the note preserves that snapshot and the pending-validation caveat.[6]
- Evidence captures and the citation ledger are saved under `/opt/data/obsidian-vault/.research/`.

## Sources

[1] https://research.meta.ai/blog/psival — Meta: PSIVal
    > "On our suite of 37 scenarios, even our strongest model barely passes one run in four."
[2] https://www.neoteo.com/en/what-metas-psival-benchmark-measures-and-what-its-scores-mean — NeoTeo: Meta PSIVal benchmark
    > "Meta reports 37 scenarios, six Muse configurations and five rollouts per configuration in PSIVal v0.2.5."
[3] https://rocm.blogs.amd.com/software-tools-optimization/moat-agent-ports/README.html — AMD ROCm: MOAT agent ports
    > "As of November 30, 2026, the effort has completed 127 CUDA-to-HIP ports, with 119 upstream pull requests opened and 38 merged or landed."
[4] https://github.com/AMD-Ecosystem/moat — AMD-Ecosystem MOAT repository
    > "MOAT ports popular CUDA GitHub projects to ROCm/HIP, one repo at a time."
[5] https://phoronix.com/news/AMD-MOAT-AI-Porting-CUDA-Code — Phoronix: AMD MOAT
    > "As of the end of November, MOAT has completed porting of 127 programs from using CUDA to HIP."
[6] https://raw.githubusercontent.com/unitreerobotics/unitree_robotskills/main/README.md — Unitree RobotSkills README
    > "Unitree RobotSkills is Unitree's official open-source skill library for its robots."
[7] https://raw.githubusercontent.com/unitreerobotics/unitree_robotskills/main/docs/skill-conventions.md — Unitree RobotSkills conventions
    > "Recalibrate as the skill's documentation describes for every new robot or site."
[8] https://robrief.com/en/articles/unitree-robotskills-agent-skills-hand-measured-not-trained — Robrief: Unitree RobotSkills
    > "The demo videos are sped up, with part of the wait for model reasoning cut."
