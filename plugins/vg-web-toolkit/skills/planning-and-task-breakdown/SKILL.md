---
name: planning-and-task-breakdown
description: Plan a feature, architectural change, or multi-step web project when the user requests a plan or when implementation has meaningful dependencies, unresolved requirements, or rollout risks.
license: MIT
metadata:
  author: Addy Osmani
---

# Planning and Task Breakdown

1. Establish the goal, acceptance criteria, and scope. Read applicable project guides and inspect the relevant code, configuration, consumers and checks. Resolve only questions that materially change the plan.
2. Start with the smallest change that fits the existing architecture. Record an architectural decision when its alternatives have meaningful trade-offs. Include version constraints, integration or migration risks, and assumptions requiring verification.
3. Identify dependencies and sequence small, observable slices. Prefer slices that exercise a meaningful path through the real entry point. Separate independently verifiable work, and identify the check that proves each outcome.
4. Choose verification checkpoints proportional to risk. Define what counts as complete and what evidence is still needed. Include rollout order or recovery only where the change warrants it.
5. Present the plan in the requested format or the project's existing planning location. Use the [task and checkpoint templates](references/TASK-TEMPLATE.md) when the task needs a detailed plan.

For a well-understood small change, describe the expected outcome and the check that will establish it.
