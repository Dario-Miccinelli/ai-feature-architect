# AI Feature Architect

Plan, implement, and review features in your own repository with a team of AI agents.
One coordinator launches a fresh subagent for each role, checks the results against your code, and reports what changed.

## Install with an AI agent

**Paste this into Codex** to install the skill for your projects.

```text
$skill-installer Install the skill from https://github.com/Dario-Miccinelli/ai-feature-architect/tree/main/skills/ai-feature-architect
```

Open your project in Codex and start a new chat. If the skill doesn't appear, restart Codex.

<details>
<summary>Using another coding agent?</summary>

Paste this into an agent that supports the Agent Skills format and can read GitHub.

```text
Install ai-feature-architect from https://github.com/Dario-Miccinelli/ai-feature-architect.
Inspect skills/ai-feature-architect/SKILL.md and its referenced files first.
Copy only the complete skills/ai-feature-architect folder into your personal
skills directory. Keep the subfolders intact. Do not run project scripts
or overwrite an existing installation. Verify the installed files and tell
me how to invoke the skill in this agent.
```

Your host must support launching distinct subagents. Discovery and invocation syntax vary by host.
The examples below use Codex.

</details>

<details>
<summary>Install manually or limit the skill to one repository</summary>

Copy the entire [skill folder](skills/ai-feature-architect) to one destination.

| Scope | Codex location |
| --- | --- |
| Personal | `~/.agents/skills/ai-feature-architect/` |
| One project | `<repo>/.agents/skills/ai-feature-architect/` |

Check that `SKILL.md`, `roles.md`, `LICENSE`, `modes/`, and `agents/` are directly inside the destination.
See the [Codex skills guide](https://learn.chatgpt.com/docs/build-skills) for discovery settings.

</details>

## Choose a mode

| Mode | Distinct subagents | What you get | Edits project files? |
| --- | ---: | --- | --- |
| `--plan` | 3 | A design grounded in your code, trade-offs, tasks, and acceptance tests | No |
| `--implement` | 6 | Code changes, tests, and a review of the combined patch | Yes |
| `--review` | 3 | Prioritized findings with file locations, triggers, and suggested fixes | No |

These counts exclude the coordinator. Every role gets its own agent automatically.
Agents can run in waves when the host limits parallel work.

## Usage

Paste these prompts into chat. Try the first one to see how the skill reads your code.

**Plan a feature**

```text
$ai-feature-architect --plan Add CSV export to the reports page.
Preserve the current filters and access rules.
```

**Implement the feature**

```text
$ai-feature-architect --implement Add CSV export to the reports page.
Test filtered results and access restrictions.
```

**Review the changes**

```text
$ai-feature-architect --review Check my local changes. Could the export
include rows the current user cannot see?
```

## How the agents work

The **Mapper** traces the current behavior while the **Designer** compares
solutions. The **Architecture Reviewer** challenges their proposal.
In implementation mode, the **Implementer** and **Test Engineer** work on
separate files. The **Code Reviewer** checks the combined change.

For a review alone, the coordinator sends the same change to the Mapper,
Code Reviewer, and Test Engineer. It verifies findings before reporting them.

- **Languages.** The skill reads each project's build files, tests, and CI configuration. Running checks requires the project's own tools.
- **Delegation.** Each run reports the actual agents and their contributions. If any role cannot get a distinct worker, the run stops and lists the missing roles and any partial edits.
- **Scope.** Planning and review leave your code untouched. Implementation stays local. The skill does not publish or deploy changes.

## Examples

[Try the three demos](examples/README.md) · [Read a C# checkout plan](examples/PLAN.md) · [Trace a Python-to-JavaScript bug](examples/RUN.md) · [Evaluate agent behavior](evals/README.md)

## License

[MIT](LICENSE) © 2026 Dario Miccinelli.
