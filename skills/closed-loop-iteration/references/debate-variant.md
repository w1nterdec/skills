# Multi-agent debate variant

Escalation path for bigger tasks:

- Phase 1: spawn stance agents with genuinely opposing briefs (for example visual, content, performance, accessibility, SEO, and a skeptic arguing for freezing/doing nothing). They debate at least three rounds: opening claims, cross-rebuttal/adjudication, convergence to a concrete plan. The skeptic must be allowed to win.
- Phase 2: red-team the converged plan for at least three more rounds from independent angles (feasibility against the actual source, verification/regression, side effects and values/constraints). Verify premises in the real code or data before accepting them; false premises get corrected on the record. Revise the plan each round and cut items that do not survive.
- Phase 3: execute only the surviving plan, in small batches with verification after each batch, then confirm the result live.
- Spawn a separate supervisor subagent that does not do the work: it checks round counts, skipped steps, padding, and whether execution truly shipped, and independently re-verifies the live result.
- Archive the debate record (stances, adjudications, plan evolution, execution, leftovers) in a workspace file and report it to the user.
- A stalled push or approval step is reported as not shipped, never dressed up as done; re-dispatch only the blocked step.
