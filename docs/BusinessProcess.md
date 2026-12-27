# Create a Business Process

## Create the first process

1. Open a repository containing a Business Process Catalogue. On the Business Processes tab, right-click the top-level Business Processes folder or No business processes. Choose Add child → Business Process….

2. In New Business Process enter a distinct name, a definition and examples, one per line. Trigger describes the event that starts the process. Preconditions state what must already be true. Outcome describes the result.

3. Choose Save Draft. An unnamed draft can be resumed, but applying a new process requires a name. Expand the saved row to add roles and transactions. Right-click the row and choose Edit process draft… to revise the narrative.

## Verify the result

Use Details → MDR Part 1 — review and edit… to check progress. To carry multiple new processes into one repository, save the current process to a new model copy and open that copy before creating the next. Drafts are scoped to individual processes.

## Worked example 1 of 7 · Start a practice process

A bank reports a credit to a resident. Create a separate draft in the corpus copy for this single delivery.

1. Right-click the top-level Business Processes folder. Choose Add child → Business Process…. Name the process CreditEntryPractice.

2. Enter the definition “A bank reports an incoming payment to a resident.” Add a current-account example. Set Trigger to “An incoming payment is credited.”

3. For Preconditions enter “The resident holds a current account.” For Outcome enter “The resident receives a statement.” Choose Save Draft.

**Check your work.** Expand CreditEntryPractice [Draft]. Business Roles and Business Transactions should both be available. The generated XMI IDs in your copy will differ.

![The trigger is the incoming credit. The outcome is delivery of the statement.](images/BusinessProcess.png)

*The trigger is the incoming credit. The outcome is delivery of the statement.*

**Next** · [Worked example 2 of 7 · Define the two responsibilities](BusinessRole.md)

## Related topics

- [Add or assign a Business Role](BusinessRole.md)
- [Create a Business Transaction](BusinessTransaction.md)
- [Save, resume and discard drafts](drafts.md)
