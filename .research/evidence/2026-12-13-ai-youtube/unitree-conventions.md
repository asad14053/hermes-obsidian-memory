Each skill is a self-contained directory under `skills/`, named `<robot>-<task>`.

| Part | Purpose |
| --- | --- |
| Instructions | `SKILL.md`: how to perform the task, what to check at each step and when to stop |
| Tools | Scripts, CLIs, a local service or MCP tools: capture images, move, open and close the gripper, return home and so on, all with bounds |
| Configuration and calibration | Parameters of the robot, the cameras and the scene |
| Documentation | A README for people: installation, calibration, usage and known limitations |

...

- **Configuration and calibration**: the calibration shipped with a skill comes from a reference setup and is only a starting point. Recalibrate as the skill's documentation describes for every new robot or site.
- **Secrets**: model keys and robot credentials come from the local environment and never enter Git.