---
name: closed-loop-iteration
description: "Use when the user asks for iterative optimization, a quality pass, hardening, multi-round review, or multi-agent debate of a deliverable (site, README, plan, document, codebase), or says 闭环迭代, 辩论, 审计方案, 质检, or 优化迭代. Skip for one-shot factual answers and single quick fixes with no review loop."
license: MIT
metadata:
  version: "1.1.0"
  author: w1nterdec
---

# Closed-loop iteration

## When to use this

- Use this when the user asks for iterative optimization, a quality pass, hardening, or repeated improvement of a deliverable such as a website, README, plan, document, or codebase.

- Use this when a first version already exists and the risk is blind spots in your own plan rather than missing effort.

- Skip this for one-shot factual answers and for tasks where the user wants a single quick fix with no review loop.

## Inputs and outputs

- Take as input the target deliverable, its live location if any, the constraints that must not break, and the user's authorization scope.

- Produce as output a per-round record of findings, fixes, evidence, and leftovers, plus a final verdict that separates verified results from items only the user can finish.

- Keep the record in the final report, and in a workspace file when the loop spans multiple sessions.

## Step 1: Propose the plan by answering the assignment question

- Answer the question "if you were assigned this task, what steps would you take" before touching anything.

- Name the steps, the references or benchmarks you will compare against, and how each step will be verified.

- Ground the plan in the current state. Read the source, fetch the live version, and check recent history instead of planning from memory.

- Write the plan as a checklist concrete enough that a later audit can point at specific items and call them weak.

## Step 2: Audit the plan by answering the audit question

- Answer the question "if you were auditing this plan, how would you do it" against your own plan, honestly and without protecting it.

- Attack dependencies first. Name every third-party service, borrowed layout, stale data source, and fragile delivery path the plan relies on.

- Attack blind spots next. Name what the planned checks cannot see, such as real-device rendering, interaction states, slow networks, stale screenshots, or content quality behind a polished shell.

- Attack verification closure. Flag every step that ends at "it loads" or "it looks fine" without evidence a user would accept.

- Attack measurement. Flag outcomes with no feedback loop, where success would be judged by feeling.

- Rank findings by impact and turn each surviving finding into a concrete fix or an explicit accepted risk.

## Step 3: Improve against the audit, then push back around the loop

- Implement fixes for the ranked audit findings, smallest reversible change first, and verify each fix with evidence such as a build, a live fetch, a parsed file, or a checked link.

- Ship or save each round's fixes before starting the next round, so the next audit examines reality rather than intentions.

- Treat the improved result as the new audit object. Repeat steps 1 to 3 on it, asking what the previous round missed, broke, or left inconsistent.

- Run at least three rounds. Each round must produce a real change or a real verified conclusion. Never pad a round with cosmetic churn to reach the count.

- Record every round with four entries. Findings, fixes, evidence, and leftovers carried into the next round.

## Variants (load on demand)

- Site/README quality pass or hardening: read `references/quality-pass.md` and run the scripts in `scripts/`.
- Larger optimization with multi-agent debate: read `references/debate-variant.md`.

## Standing preferences that shape every loop

- Design replication means screenshot plus code-structure dual analysis of the reference, measured parameters, never inference from page text alone.
- Content emphasis is outlook/vision over current achievements.
- Fast iteration, short feedback, keep old versions for comparison.
- Act boldly on routine work without asking permission; still confirm before spending money, messaging other people, or deleting/cancelling the user's things.

## Stop conditions

- Stop after at least three rounds when remaining findings are only items the user must do by hand, content-layer gaps no polish can fix, or accepted risks already reported.

- Stop early and report if a fix would break a stated constraint, needs credentials or payment, or requires deleting or cancelling something of the user's.

- Report leftovers as a separate list with the exact manual action each one needs, never buried inside the success summary.
