# Implement

1. Dispatch Mapper and Designer independently. Revalidate any supplied plan
   against the current tree. Draft the smallest coherent change and have the
   Architecture Reviewer challenge its contracts and acceptance tests. Resolve
   blockers before writing. Continue directly when implementation is authorized.
2. Capture relevant baseline checks where practical. Define file ownership and
   the shared interface. Launch Implementer and Test Engineer with separate paths.
   If tests live beside production code in the same file, serialize their edits
   and pass the latest version forward. The coordinator owns integration.
3. Compare the integrated patch to the baseline. Verify every affected package
   using discovered commands. Start focused, then broaden as appropriate. For
   cross-language changes, test the actual producer-to-consumer boundary.
   Distinguish tool failures, prior failures and regressions. Never weaken a
   test to obtain a pass.
4. Give the Code Reviewer the original request, baseline, combined delta and
   check outcomes. Launch a fresh read-only reviewer who did not author the patch.
   Independently verify findings. Return confirmed defects to the owner, rerun
   affected checks and request another review. After two unsuccessful repair
   cycles or a repeated blocker, stop and report remaining work. Preserve edits.
5. Report changed paths, behavior, checks with outcomes, review findings and
   remaining risks. Mark incomplete or unverified work explicitly. Include
   rollout or rollback notes for persistent or externally visible changes.
