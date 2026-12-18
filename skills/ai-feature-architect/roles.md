# Specialist briefs

Dispatch only the assigned brief. Every worker reports scope inspected, findings
with relative paths and symbols or lines, relevant unknowns and a recommendation.
Writers also return changed files and exact checks attempted with outcomes.

| Specialist | Assignment |
| --- | --- |
| Mapper | Trace requests through storage and downstream consumers. Locate duplicated behavior, compatibility promises, package boundaries and local verification commands. Identify what is absent. |
| Designer | Independently inspect conventions. Compare a minimal compatible design with one viable alternative. State costs, rollout constraints and what would reverse the choice. |
| Architecture Reviewer | Challenge the candidate with a counterexample. Check migration, failure, replay and compatibility risks where applicable. Give observable test oracles. Separate blockers from assumptions. |
| Implementer | Own assigned production paths only. Implement the agreed behavior in the native style. Preserve unrelated changes. Flag scope gaps before expanding the patch. |
| Test Engineer | Derive tests independently from requirements. Cover success, boundary, failure and existing behavior. In implementation mode own assigned test paths only. In review mode identify missing coverage and provide a reproduction without edits. |
| Code Reviewer | Independently inspect the actual delta against its baseline and affected callers. Look for regressions, unintended exposure, data loss and unjustified complexity. Give a trigger, consequence and smallest fix per actionable finding. Never edit. |

For multiple packages, split implementation by ownership only after agreeing on
shared names, wire formats, versioning and compatibility. Assign a single owner
to shared schemas and lockfiles. The coordinator verifies the integrated path.
