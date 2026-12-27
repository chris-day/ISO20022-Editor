# Walkthrough · Credit Entry

Extract [models.zip](https://github.com/chris-day/ISO20022-Editor/releases/tag/2.10.0) and copy `ISO20022_corpus_draft_v2.4.0.iso20022` to a writable folder. Open the copy. In this walkthrough you will trace an incoming payment without editing the recorded process.

## Find the parent and both branches

1. Find Credit Entry in Business Processes. Select Use Case · PlantUML. Payment Processing is its parent. Expand Included processes to find Credit Entry Through Current Account and Credit Entry Through Transit Account.

2. Expand Business Transactions under each child. Open Credit Entry Transaction Reporting (Current Account), then Credit Entry Transaction Reporting (Transit Account). Each child has its own transaction.

## Check the roles and deliveries

3. In Participants and Their Roles, check both transactions. Bank maps to Financial Institution / Bank and Resident maps to Resident. Select a participant and use Participant Trace to verify the role belongs to the correct child.

4. In Sequence · PlantUML, compare the two branches. The current account has five transmissions. The transit account has six, with CustomerCreditTransferInitiation at position 3.

5. For the current account, open Communication · PlantUML. Filter Sender to Bank. The three matches are 1, 3 and 5. Select BankToCustomerStatement and follow its definition to camt.053.001.14.

6. Both branches have transactions, participants and linked roles. This is structural completeness. The corpus uses a placeholder transport mode. The seven exercises use a separate draft to demonstrate full MDR Part 1 coverage.

**Next** · [Start a practice process](BusinessProcess.md)

## Related topics

- [Add or assign a Business Role](BusinessRole.md)
- [Participants and occurrence bounds](Participant.md)
- [MDR Part 1 completeness](coverage.md)
