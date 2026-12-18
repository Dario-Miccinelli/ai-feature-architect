# AI Feature Architect

A Codex skill that coordinates six specialist roles to **plan, implement and review** features in an existing codebase.

```text
$ai-feature-architect --implement Add an on_hold order status.
Keep the Python API and JavaScript UI in sync. Use specialist agents.
```

The Python producer silently rewrites unknown values. A UI change alone looks
correct in isolation and still displays “Unknown” in production. Try the
[broken patch](examples/review/partial.diff), then compare it with the
[working solution](examples/solution.patch) and its cross-language test.

## Choose a mode

| Prompt token | What the coordinator delivers | Project writes |
| --- | --- | --- |
| [`--plan`](skills/ai-feature-architect/modes/plan.md) | Source references, architecture options, Mermaid diagram, ordered tasks and acceptance tests | None |
| [`--implement`](skills/ai-feature-architect/modes/implement.md) | Scoped code changes, regression tests, executed checks and a final review | Code and tests |
| [`--review`](skills/ai-feature-architect/modes/review.md) | Ranked findings, reproduction steps, evidence and suggested fixes | None |

These are prompt tokens for Codex. Paste them into chat. When omitted, the
coordinator infers intent and defaults to planning for ambiguous requests.
Review runs project checks only on request. Publishing and deployment remain
outside the workflow.

## Install

Copy the entire [ai-feature-architect folder](skills/ai-feature-architect)
including its mode files into one of these locations.

| Scope | Destination |
| --- | --- |
| Your projects | `~/.agents/skills/ai-feature-architect/` |
| One repository | `<repo>/.agents/skills/ai-feature-architect/` |

Open the target repository in Codex and start a fresh session. Enable subagents
in your host and ask for them explicitly. To try the examples without installing,
replace `$ai-feature-architect` with `Use skills/ai-feature-architect/SKILL.md`
from this repository's root.

## Try it in three independent sessions

### 1. Plan a C# checkout change

```text
$ai-feature-architect --plan Use specialist agents to plan the feature in
examples/checkout/REQUEST.md. Inspect only examples/checkout/.
What happens if the same order ID is submitted twice?
```

Compare the answer with the [worked plan](examples/PLAN.md). Look for a
specific decision about retries and a test that distinguishes merchandise
from shipping. No .NET SDK is required for this exercise.

### 2. Review a proposed change without applying it

```text
$ai-feature-architect --review Use specialist agents to review
examples/review/partial.diff against examples/orders/ and its README.
Follow the data across both languages. Do not apply the patch.
```

A useful finding identifies the producer's allowlist, traces the wire value
to the UI and provides a failing input. Run this before editing the fixture.

### 3. Implement a feature across Python and JavaScript

Use a disposable checkout with Python 3.10+ and Node.js 20+ available.

```text
$ai-feature-architect --implement Use specialist agents to implement
the request in examples/orders/README.md. Restrict changes to examples/orders/.
Run both unit suites and an end-to-end test. Document the commands.
Do not consult the reference patch.
```

[See the recorded exercise and replay instructions](examples/RUN.md).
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

The [coordinator](skills/ai-feature-architect/SKILL.md) dispatches
[specialists](skills/ai-feature-architect/roles.md) in waves. Readers work
independently. Writers get distinct files. Shared files are edited in sequence.
The coordinator checks the combined change and reports unresolved risks.

Codex supplies model access, tools, permissions and worker slots. Six roles can
run across fewer workers. If delegation is unavailable the coordinator discloses
local passes. Add “require real subagents” to stop instead. Parallel work can
increase token usage.

## Bring your own stack

The skill has no language allowlist or runtime dependency. It discovers build
and test commands per package from the repository. Execution depends on the
toolchains available in your environment. Missing checks are reported.

```text
$ai-feature-architect --plan Use specialist agents to design cursor pagination
for our Go API and TypeScript client. Keep existing clients working.
```

```text
$ai-feature-architect --implement Use specialist agents to add a dry-run
option to this Rust CLI. Preserve exit codes and run the project's checks.
```

```text
$ai-feature-architect --review Use specialist agents to compare HEAD with
the merge base of main. Check Kotlin callers of the changed Java interface.
```

## Verification

Run `python -m pip install PyYAML` and `python -m unittest discover -s tests -v`
for package checks. CI also builds the C# fixture and replays the Python/Node
solution. The [behavioral rubric](evals/README.md) covers model decisions
and delegation separately. CI makes no model calls.
