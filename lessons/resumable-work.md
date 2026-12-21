# Resume from evidence

Use when: resuming jobs, uncertain submissions or batch handoffs.

- Recheck workspace, branch, edits, scope and pauses. Only an authorized replacement supersedes a rule. Timestamps and summaries grant nothing.
- Check the queue and owner by stable ID + input revision. Record consequential intent before sending. Reuse existing receipts for state, next step and retry time. Omit secrets. Reconfirm UI targets after layout changes.
- After a timeout, check provider state before resubmitting. Reuse completed results and wait on pending ones. Retry within budget only after confirmed non-execution or under a still-valid idempotency guarantee with identical key and parameters. Hold unknowns and proceed elsewhere.
- Honor reset times and zones. Back off transient failures with a limit. Avoid paid polling. Verify the worker and timer before promising resumption. Stop identical deterministic retries.
- Count unique accepted IDs only, up to the authorized target.

**Lost receipt.** Resume twice after acceptance. Match the provider record by ID and revision. Expect one submission, even if titles repeat. If the key expired, the provider may treat reuse as a new request. Reconcile again. If the outcome remains unknown, hold the action.

[AWS retries](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) · [Stripe idempotency](https://docs.stripe.com/api/idempotent_requests)
