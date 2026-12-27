# Create a Business Process

## Create the first process

1. Open a repository containing a Business Process Catalogue. On the Business Processes tab, right-click the top-level Business Processes folder or No business processes. Choose Add child → Business Process….

2. In New Business Process enter a distinct name, a definition and examples, one per line. Trigger describes the event that starts the process. Preconditions state what must already be true. Outcome describes the result.

3. Choose Save Draft. An unnamed draft can be resumed, but applying a new process requires a name. Expand the saved row to add roles and transactions. Right-click the row and choose Edit process draft… to revise the narrative.

## Verify the result

Use Details → MDR Part 1 — review and edit… to check progress. To carry multiple new processes into one repository, save the current process to a new model copy and open that copy before creating the next. Drafts are scoped to individual processes.

## Worked example 1 of 7 · Start a practice process

A customer wants a bank to open a current account. Use a disposable copy of DemoBP-BT-Dump.iso20022.xml. The example values are for training.

1. Right-click the top-level Business Processes folder. Choose Add child → Business Process…. Name the process AccountOpeningPractice.

2. Enter the definition “An applicant asks a bank to open an account.” Add a current-account example. Set Trigger to “The applicant submits a signed request.”

3. For Preconditions enter “The applicant has supplied identification.” For Outcome enter “The bank receives the request for review.” Choose Save Draft.

**Check your work.** Expand AccountOpeningPractice [Draft]. Business Roles and Business Transactions should both be available. The generated XMI IDs in your copy will differ.

![The process narrative records what starts the request and what has happened at the end.](images/BusinessProcess.png)

*The process narrative records what starts the request and what has happened at the end.*

**Next** · [Worked example 2 of 7 · Define the two responsibilities](BusinessRole.md)

## Related topics

- [Add or assign a Business Role](BusinessRole.md)
- [Create a Business Transaction](BusinessTransaction.md)
- [Save, resume and discard drafts](drafts.md)
