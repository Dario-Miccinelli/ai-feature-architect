# Plan

Inspect only. Do not execute project code. Dispatch Mapper and Designer
independently. Verify their references and draft a candidate with explicit invariants.
Give the Architecture Reviewer that candidate and the original requirements.
Resolve disagreements against source. Mark unresolved product choices.

Return a decision and a backlog in Markdown.

1. State outcome, non-goals, assumptions and blockers.
2. Trace the existing flow with paths and symbols. Diagram the proposed flow
   in Mermaid, labeling new components.
3. Compare options, recommend one and identify a condition that reverses it.
4. Give ordered tasks with IDs, dependencies, affected locations and observable
   acceptance criteria. Map each requirement to a task and proposed test,
   including failure and regression cases. Check dependencies for cycles.
5. Explain rollout, rollback and compatibility where relevant. Identify what
   the challenge changed. Mark gaps as provisional with a next investigation.
