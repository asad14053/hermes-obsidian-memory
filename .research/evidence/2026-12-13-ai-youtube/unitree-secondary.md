1. [Home](https://robrief.com/en)
2. / [Embodied AI & Foundation Models](https://robrief.com/en/topics/embodied-ai)
3. / Unitree open-sources robot skills for Claude Code and Codex, and grows the library from 10 to 17 in a day
[Embodied AI & Foundation Models](https://robrief.com/en/topics/embodied-ai)

# Unitree open-sources robot skills for Claude Code and Codex, and grows the library from 10 to 17 in a day
Unitree's RobotSkills lets a coding agent run its R1 and G1 robots through written instructions and bounded tools, with no data collection or training. The skills add up fast because they are hand-measured procedures, and those measurements are what a new site has to redo.

...

Unitree has released RobotSkills, an open-source library that lets an AI coding agent such as Claude Code or Codex operate its robots.
Each skill is a `SKILL.md` file of instructions plus code tools, and Unitree says a robot can then paint, play board games or tidy a desk "with no data collection and no model training." The library is under the Apache 2.0 license and covers the R1-D, R1-7a and G1-D. At launch on Dec.
11 it held **10** skills across **8** kinds of task, all validated on real robots, MyDrivers reported. The repository now lists **17** skills across **15** kinds of task.
The skill count rose that fast because a skill is a written procedure. The marker-sorting skill for the R1-7a arm is written for a **4×6** marker box, pens **153 to 155 mm** long and slots **17.5 to 17.8 mm** apart. "All numbers here were measured on the real robot; they are starting points, not laws," the file says.
Unitree's conventions say the same about every skill: the shipped calibration comes from a reference setup, and it must be redone for every new robot or site. What Unitree has open-sourced is a way for engineers to write robot know-how down for an agent, not a robot that has learned it. A new site still means new measurements.

## The agent plans; bounded tools move the arm
Each skill's tools capture images, move the arm, open and close the gripper and return home, "all with bounds." That keeps the language model at the level of looking and deciding, unlike a [VLA model](https://robrief.com/en/glossary/vla-model) , which turns camera input into motor commands it learned from data.
Unitree lists DeepSeek, Qwen, Claude and GPT among supported model families, but the skill table names a model for each skill: **12** of the **17** list Anthropic's Claude Fable 5.2, and only marker sorting lists a Chinese model, DeepSeek 4.1 Flash, alongside Claude and GPT. The demo videos are sped up, with part of the wait for model reasoning cut.

...

## Robrief Weekly
One email a week with the robotics news that matters. Free, unsubscribe anytime.
Email address Subscribe
Not everything added since launch has run end to end. The README says end-to-end hardware validation of the six R1-D household skills is still pending.
The marker file shows what a working skill costs. About a third of the pens dropped into the box stand tilted and need to be reseated, it says, and an operator should "budget time for one extra recovery per pen."

## Sources Sources verified
1. 1. [Unitree RobotSkills README on GitHub, accessed Dec 12, 2026](https://github.com/unitreerobotics/unitree_robotskills) github.com
2. 2. [Unitree RobotSkills r17a-marker-sort SKILL.md on GitHub, accessed Dec 12, 2026](https://github.com/unitreerobotics/unitree_robotskills/blob/main/skills/r17a-marker-sort/SKILL.md) github.com
3. 3.
[Unitree RobotSkills skill conventions on GitHub, accessed Dec 12, 2026](https://github.com/unitreerobotics/unitree_robotskills/blob/main/docs/skill-conventions.md) github.com
4. 4. [Robot Pro via ifeng, Dec 12, 2026: 宇树开源了16项绝活儿！DeepSeek Harness上也能用](https://tech.ifeng.com/c/8ynC4eAdaBZ) tech.ifeng.com
5. 5. [MyDrivers, Dec 11, 2026: 一句话让机器人学会画画、下棋！宇树开源机器人技能框架：无需训练模型](https://news.mydrivers.com/1/1172/1172753.htm) news.mydrivers.com

## Companies
* [Unitree](https://robrief.com/en/companies/unitree)

## Key terms
* [What is a VLA (vision-language-action) model?](https://robrief.com/en/glossary/vla-model)
* [What is a humanoid robot?](https://robrief.com/en/glossary/humanoid-robot)
* [#Unitree](https://robrief.com/en/tags/unitree)
* #RobotSkills
* [#open source](https://robrief.com/en/tags/open-source)
* [#AI agents](https://robrief.com/en/tags/ai-agents)
* #Agent Skills
* #Claude Code
* #Codex
* [#DeepSeek](https://robrief.com/en/tags/deepseek)
* #R1
* #G1

...

## Related briefings
[More in Embodied AI & Foundation Models →](https://robrief.com/en/topics/embodied-ai)
[Embodied AI & Foundation Models](https://robrief.com/en/topics/embodied-ai)

### [Archon's Anchor 1 controller lifts humanoid teleoperation from 9 to 43 good demos an hour on a Unitree G1](https://robrief.com/en/articles/archon-anchor-1-teleop-demos-9-to-43-per-hour)
Shanghai startup Archon Robotics released Anchor 1, a whole-body controller that tracks five body points and cut real-robot wrist error by 28% against the best baseline. Its biggest gain is in collecting training data, not yet in autonomous work.

...

### [Apple's HALO trains a Unitree G1 in 1,000 simulated homes and hits 91% in six real ones it never saw](https://robrief.com/en/articles/apple-halo-humanoid-91-percent-unseen-homes)
Apple researchers trained a humanoid's home skills on simulated data, with no teleoperation, and report 91% success across 360 real trials. The paper's own numbers show the next limit is skill design, not data.

...

### [FLAIR opens Hong Kong's first embodied AI hub with seven robot partners](https://robrief.com/en/articles/hong-kong-flair-embodied-ai-hub)
FLAIR, the Hong Kong Industrial AI and Robotics Centre under the Hong Kong Productivity Council, opened the Embodied AI International Applications Hub on Oct 15 with seven technology partners and eight international scenario partners.

...

## Robrief Weekly
One email a week with the robotics news that matters. Free, unsubscribe anytime.
Email address Subscribe
[](https://robrief.com/en)
The latest in robotics, explained clearly — for builders and the curious.

## Topics
[Humanoids](https://robrief.com/en/topics/humanoids) [Embodied AI & Foundation Models](https://robrief.com/en/topics/embodied-ai) [Dexterous Hands & Hardware](https://robrief.com/en/topics/hands-hardware) [Autonomous Driving & Logistics](https://robrief.com/en/topics/autonomy-logistics) [Industrial Robots](https://robrief.com/en/topics/industrial) [Funding & Companies](https://robrief.com/en/topics/funding)