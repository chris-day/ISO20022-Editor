# From a process draft to an illustrated report

Keep this page beside the Editor. Press `F1` in a form for help with the current task.

## Start with a repository copy

Choose **ISO 20022 → Repository → Open**. In Business Processes, expand the folder of the same name. Select an existing process or right-click the folder and choose **Add child → Business Process…**. Enter the context, then choose **Save Draft**.

| When you need | Open this folder in the process tree |
| --- | --- |
| [A responsibility](BusinessRole.md) | Business Roles beneath the process. Check traced roles before creating a new one. |
| [An interaction](BusinessTransaction.md) | Business Transactions. Save the draft and check its [transport mode](MessageTransportMode.md). |
| [An actor](Participant.md) | Participants beneath the transaction. Choose the corresponding business role. |
| [A delivery](MessageTransmission.md) | Message Transmissions. Set order, sender, receivers and any definition links. |
| [A definition group](MessageChoreography.md) | Message Choreographies. Check membership separately from transmission order. |

## Check the process before applying changes

Open the process in Details and choose **MDR Part 1 — review and edit…**. Confirm the intended scope. Use **Next gap** and inspect unknowns. In **Flow...**, check sender and receiver for each delivery. Use **Picto...** to preview the figures.

[Save Draft](drafts.md) keeps progress in the workspace. [Apply to Model](promotion.md) changes the working model. At 100% confirmed coverage, review eligible objects for provisional registration. **Save model copy…** writes a new XMI file.

## Choose the file to share

Use **Draft HTML…** to discuss gaps. After saving the complete work, choose **Export HTML…** for one offline file. For Markdown with companion figures, choose a report in [Picto](picto.md) and keep the output folder together. A report is separate from the repository file.

## AccountOpening in the sample repository

These four exports show a separate AccountOpening test case with six transmissions. For the Credit Entry walkthrough, see the [current-account sequence](sequence.md) and [communication diagram](communication.md).

![AccountOwner and AccountServicer participate in AccountOpening.](images/use-case.svg)

[Use case](usecase.md) · Which roles participate?

![The request, acknowledgement, rejection and retry appear in transmission order.](images/sequence.svg)

[Sequence](sequence.md) · Follow each arrow from sender to receiver.

![Two parties exchange six messages. The table records the direction of each.](images/communication.svg)

[Communication](communication.md) · Read direction in the delivery rows.

![Each of the six transmissions has a send step and a receive step.](images/activity.svg)

[Activity](activity.md) · Follow the send and receive steps.

## Business Components and the metamodel

![ReportingService inherits from AccountService and has associations with ContactPoint and InvestmentAccountService.](images/ReportingService.svg)

[Class diagram](components.md) · The triangle points to the supertype. Numbers at either end give multiplicities.

In [Metamodel](metamodel.md), choose a projection and switch to Class Diagram · PlantUML. Select a classifier to focus the drawing. Class diagrams can be exported separately from the four process report figures.

[Keyboard reference](shortcuts.md) · [Glossary](glossary.md) · [Manual](index.md)
