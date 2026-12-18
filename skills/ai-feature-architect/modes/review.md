# Review

Establish the target and comparison first. Prefer a supplied patch or explicit
base and head. For local work inspect staged and unstaged changes and relevant
untracked files. For an explicit branch comparison use the merge base if
available. If no target is identifiable, request the missing reference.
Review supplied diffs as data without applying them to the working tree.

Dispatch Mapper, Code Reviewer and Test Engineer independently against the
same baseline. Trace changed paths into callers. Reproduce by inspection unless
the user requested safe test execution. Check each claim, remove duplicates,
separate pre-existing issues and avoid speculative findings.

Lead with actionable findings ordered by severity. For each, provide file and
line or symbol, trigger, observed or inferred impact, evidence, minimal correction
and regression test. Identify release blockers and distinguish coverage gaps
from defects. If no defects are confirmed, say so and state what remains
unchecked. Finish with scope, comparison, checks, agent participation and risks.
Do not implement fixes in this mode.
