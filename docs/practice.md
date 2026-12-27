# Walkthrough · add a missing role

Use a copy of the business-process demo if available. The example uses AccountClosing. The same steps work with another process that has a transaction and participants.

## Find the gap

1. Use Find in Repository to locate AccountClosing. Expand it in Business Processes → Business Processes. Review Business Roles. A role traced through a participant may belong to another process. Check its owner before adding a local role.

2. Select AccountClosing and choose MDR Part 1 — review and edit…. Note the role and participant checks. Close the review or keep it beside Selection.

## Add and verify

3. Right-click Business Roles under AccountClosing. Choose Add child → Business Role…. For a practice example enter ClosingRequester and a definition describing who requests closure.

4. Choose Save Draft. Verify that the role appears beneath this process. Assign it to a participant only when the business scenario supports that assignment. Inspect the proposed replacement before confirming.

5. Reopen the review. Filter by Drafts and inspect the role. Check Use Case · PlantUML and the transaction’s Participants and Their Roles. A new role alone does not resolve a missing participant link.

6. Use Draft HTML… to check the report. Close and reopen the same source in the same workspace to verify recovery. Keep the exercise in the test copy.

## Related topics

- [Add or assign a Business Role](BusinessRole.md)
- [Participants and occurrence bounds](Participant.md)
- [MDR Part 1 completeness](coverage.md)
