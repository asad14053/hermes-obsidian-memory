<div align="center">
  <h1 align="center">Unitree RobotSkills</h1>
  <a href="https://www.unitree.com/" target="_blank">
    <img src="https://www.unitree.com/images/0079f8938336436e955ea3a98c4e1e59.svg" alt="Unitree LOGO" width="15%">
  </a>
  <p align="center"><b>The official skill library for Unitree robots · Plug into your agent and run</b></p>

...

<a href="skills/"><img src="https://img.shields.io/badge/Skills-18-2E8B57" alt="Skills"></a>
  </p>
</div>

**Unitree RobotSkills** is Unitree's official open-source skill library for its robots.
If you own a Unitree robot, connect these skills to an agent such as Codex or Claude Code and the robot can paint, play board games, tidy a desk and more, with no data collection and no model training.

## 1. Highlights

1. **Ready to use**: a skill consists of a `SKILL.md` and its code tools. Connect it to an agent and it runs.
2.
**Tested on real robots**: see the [video demos](#demo) and the validation note below the [skill list](#skills).
3. **Several robots**: supports [R1-D](https://www.unitree.com/R1-D), [R1-7a](https://www.unitree.com/R1-7a), [G1-D](https://www.unitree.com/G1-D) and more; click a model to open its product page.
4.
**Several models**: supports DeepSeek, Qwen, Claude, GPT and other model families.
5. **Several agent harnesses**: supports DeepSeek-Harness, Claude Code, Codex and other agent harnesses.
6. **Many tasks, with room for more**: 18 skills across 15 kinds of task, with more to come, for hands-on trials, embodied AI research and real-world validation.
<p align="center">
  <img src="assets/architecture.png" alt="RobotSkills architecture: agent harnesses and models on top, the Unitree RobotSkills library in the middle, and the R1-D, R1-7a and G1-D robots below" width="100%">
</p>

<a id="demo"></a>

## 2. Video Demo

<table>
  <tr>
    <td align="center" colspan="2" width="33%">

...

**Hand it to an agent**: have the agent read the skill's directory, usually starting from `SKILL.md`.
3. **Run**: the agent operates the robot step by step, following the skill's instructions, until the task is done.

## 5. Repository Layout

```text
unitree_robotskills/
├── README.md / README.zh.md / LICENSE
├── assets/                   # demo videos, previews and architecture diagrams
├── docs/
│   └── skill-conventions.md  # skill requirements and conventions
└── skills/
    ├── g1d-r1d-navigation/   # navigation on R1-D / G1-D: follows natural-language instructions, saves and returns to places

...

> **Note:** This repository contains Unitree's implementation of Robot Skills for its robots, following the open Agent Skills standard. For more information about the standard, see [agentskills.io](https://agentskills.io/); for Unitree-specific conventions, see [skill-conventions.md](docs/skill-conventions.md).

<a id="safety"></a>

## 6. Safety

>
[!WARNING]
> A moving robot can injure people and damage equipment. Know what the robot will do before you run it, stay next to it with a hardware emergency stop or a way to cut power within reach, and keep the workspace clear. You are responsible for the safe operation of your robot.

Each skill's own `safety.md` lists the specific limits of that skill.
## 7. License

This project is licensed under the [Apache License 2.0](LICENSE). Third-party components bundled with a skill keep their original licenses, which are stored alongside them.

Our goal is to give AI agents the ability to act in the physical world, achieved step by step, one robot skill at a time.