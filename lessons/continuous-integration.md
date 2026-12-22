# Continuous Integration Without Wasted Runs

Use when: planning pushes, selecting checks or handling CI failures.

**When authorized, commit in small steps and push coherent changes for feedback. Every CI run should answer a specific question.**

## When to run checks

| Stage | What to verify |
|---|---|
| While coding | Run the fastest checks that exercise the change. Reproduce bugs locally before fixing them. |
| Before pushing | Review the final diff and batch fixes before expensive checks whenever possible. Run required local checks on the stable candidate. Check which workflows the push and eventual merge will trigger. |
| Pull request | Test integration with the target branch. Run fast guards first, then affected tests and their dependents. Widen coverage for shared, high-risk or uncertain changes. |
| After merge | Verify the actual merged revision under the main branch policy. Investigate failures promptly. |
| Scheduled or release | Schedule expensive regression coverage where useful. Verify required release checks against the exact candidate. |

Check that mandatory tests are wired into a real gate. For shared limits, configuration or startup changes, run the owning local checks before pushing. Confirm the test inventory is populated, distinct and complete. Verify doubles expose calls and forward arguments.

## Push and rerun rules

- Keep PRs small enough to review. Batch related review fixes into one update. Push earlier when collaboration or a hosted-only check genuinely unblocks work.
- Avoid duplicate push and PR workflows for the same purpose. Cancel superseded PR runs only when safe. Preserve required merge and release evidence.
- On failure, read the first failing job. Verify fixes with focused tests. Batch corrections before expensive checks. For a confirmed transient failure, retry only failed or blocked jobs where supported. Investigate recurring flakes. Never rerun blindly for green.
- Focused checks diagnose failures. The final candidate must pass every required gate. Reuse a trusted pass only when policy allows and you can verify equivalent inputs, dependencies, environment and coverage. If unsure, rerun that gate.

**Track both elapsed time and total billed runner minutes.** Parallel jobs can finish sooner while costing more. Use recent runs to budget for the entire path through merge.

## Before a consequential probe or release

- Pin the reviewed commit, tree and manifest. Compare the merge result with reviewed changes. If tested and released revisions differ, establish equivalence file by file or revalidate affected behavior. Preserve checkout contents and staging state through any authorized switch.
- Inventory expected errors, writes, charges and notifications, including who receives them. Verify target, deployed revision, readiness, schema, connectivity and response parsing before dependent actions. Stop on mismatch.
- Establish console side effects before acting. Read deployment state before and after. Record each terminal result and verify the actual postcondition before advancing. Inspect pending operations instead of resending them.
- Verify staging before explicit production approval. A staging result proves only staging. Keep failed or incomplete gates visible.

## References

[Google CI](https://abseil.io/resources/swe-book/html/ch23.html) · [Meta test selection](https://engineering.fb.com/2018/11/21/developer-tools/predictive-test-selection/) · [GitHub concurrency](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#concurrency)
