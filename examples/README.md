# Try AI Feature Architect

Open this repository in Codex. Start a fresh session for each exercise.
If you have not installed the skill, replace `$ai-feature-architect` in each
prompt with `Use skills/ai-feature-architect/SKILL.md`. Run the review before
the implementation so that the original code is still available.

## 1. Plan a C# checkout change

```text
$ai-feature-architect --plan Use specialist agents to plan the feature in
examples/checkout/REQUEST.md. Inspect only examples/checkout/.
What happens if the same order ID is submitted twice?
```

Compare the answer with the [worked plan](PLAN.md). Look for a
specific decision about retries and a test that distinguishes merchandise
from shipping. No .NET SDK is required for this exercise.

## 2. Review a proposed change without applying it

```text
$ai-feature-architect --review Use specialist agents to review
examples/review/partial.diff against examples/orders/ and its README.
Follow the data across both languages. Do not apply the patch.
```

A useful finding identifies the producer's allowlist, traces the wire value
to the UI and provides a failing input. Run this before editing the fixture.

## 3. Implement a feature across Python and JavaScript

Use a disposable checkout with Python 3.10+ and Node.js 20+ available.

```text
$ai-feature-architect --implement Use specialist agents to implement
the request in examples/orders/README.md. Restrict changes to examples/orders/.
Run both unit suites and an end-to-end test. Document the commands.
Do not consult the reference patch.
```

[See the recorded exercise and replay instructions](RUN.md).
The example checks actual JSON passed between runtimes.

## How orchestration works

```mermaid
flowchart TD
    C[Coordinator scopes the request] --> M{Mode}
    M -->|Plan or implement| A[Mapper]
    M -->|Plan or implement| B[Designer]
    A --> D[Coordinator reconciles evidence]
    B --> D
    D --> V[Architecture Reviewer]
    V -->|Plan| P[Decision and backlog]
    V -->|Implement| I[Implementer]
    V -->|Implement| T[Test Engineer]
    I --> K[Integrate and run checks]
    T --> K
    K --> R[Code Reviewer]
    R -->|Confirmed defect, bounded retry| K2[Return to responsible owner]
    K2 --> K
    R -->|Report| F[Final result]
    M -->|Review| Q[Mapper + Code Reviewer + Test Engineer]
    Q --> J[Coordinator verifies findings]
    J --> F
```

## Verification

From the repository root, run `python -m pip install PyYAML` and `python -m unittest discover -s tests -v`
for package checks. CI also builds the C# fixture and replays the Python/Node
solution. The [behavioral rubric](../evals/README.md) covers model decisions
and delegation separately. CI makes no model calls.
