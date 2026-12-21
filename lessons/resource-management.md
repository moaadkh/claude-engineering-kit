# Own resources through cleanup

Use when: allocating, reusing or retiring compute, storage, jobs or services.

## Plan

- Reconcile interrupted runs. Reuse only with isolation. Label persistent resources and children with project, task, owner, purpose, ID/path and retirement condition. Omit secrets.
- Classify disposable, reusable and persistent resources. Bound storage, lifetime and cost of caches, logs, captures and services. Plan evidence retention.
- Only for heavy work, check host/device load, power, memory and free space for peak copies, transfers and recovery.

## Bound work

- Budget calls, outputs, retries and delegates together. Reuse valid results. Preview before batches. Diagnose from measured fresh input, cache reads/writes and output when available. Skip routine accounting.
- Share concurrency across workers, builds and tests. Check port ownership. Add workers only for measured gains without swapping, throttling or contention. Focus checks until inputs stabilize.
- Register teardown first. Record IDs immediately. Auto-expire disposable remote resources. Cap recording size and time, monitor growth and verify exit. Incomplete measurements are inconclusive.
- Isolate test databases by worker or run. Prefer temporary storage, migrations and synthetic seeds. Track volumes separately. No production data in local tests.

## Before removal

- Verify authority, ownership, identity, resolved path, users and references. Age, name, detachment or hashes alone cannot establish disposability. Preserve unique inputs and exact tool versions.
- Unique data requires explicit approval and an encrypted backup in a separate failure domain with verified restore. For compressed replacements verify decompressed bytes and readers.
- Reserve worktrees for isolation. Before normal removal check locks, staged, unstaged, untracked and ignored files, refs and commit recovery. Never force or broadly prune.

## Every exit, including cancellation and partial setup

- Restore settings. Release only authorized resources in reverse dependency order with native tools. Preserve original errors. Report cleanup failures. Test interruption.
- Check children and recurring costs. Only for material storage changes or cleanup, compare free space on the same volume before and after. Distinguish logical, allocated and recovered space. Count shared layers, clones and nested paths once.
- Log only exceptions with owner, reason and review date.

[Docker volumes](https://docs.docker.com/engine/storage/volumes/) · [Cache limits](https://docs.docker.com/build/cache/garbage-collection/) · [Git worktrees](https://git-scm.com/docs/git-worktree) · [GitHub artifact retention](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts)
