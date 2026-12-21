# Clean Code from Day One

Use when: implementing or refactoring logic, especially shared behavior.

**Clean code lets another engineer follow an action, find the rule that controls it, diagnose a failure and change the behavior safely.**

## Before writing code

- Trace the action from entry point to result. Search for existing rules, callers and tests before adding a new implementation.
- Give each business rule one authoritative implementation. If a policy change would require identical edits in several places, consolidate it. Keep independently changing policies separate even when they look alike.

## Make the logic easy to follow

- Name functions by their effect and values by their meaning. Include units where confusion is possible. Read the code from the caller’s perspective.
- Give each function one clear job. Handle invalid inputs early and keep the normal path easy to read.
- Separate decisions from network calls, storage and UI updates. Make dependencies, side effects and failure outcomes explicit.
- Prefer direct code. Add a layer only when it removes real duplication, isolates a changing dependency or simplifies the caller. Explain unusual constraints in comments.

## Make failures easy to fix

- Preserve the original error. At the boundary responsible for handling it, record the operation, outcome and a safe correlation ID when useful. Avoid duplicate logs, secrets and personal data.
- Reproduce the failure, find the first incorrect decision and fix it there. Test observable behavior across affected callers, including the relevant failure case. For limits, check just below, at and just above the boundary in the actual units. Mark simulated dependencies and manual checks explicitly. Turn repeat failures into deterministic tests when feasible.

**Example.** If search, maps and profiles disagree about whether a listing is public, trace all three reads to the visibility rule. Enforce it at the data source and test that a hidden listing stays hidden everywhere.

## Engineering references

[Google code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) · [Microsoft on duplication](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles) · [Swift API design](https://www.swift.org/documentation/api-design-guidelines/) · [Amazon on tracing](https://aws.amazon.com/builders-library/instrumenting-distributed-systems-for-operational-visibility/) · [Google on testing behavior](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html)
