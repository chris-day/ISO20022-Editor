# ISO 20022 Editor

**Illustrated user manual · 2.10.0** · Windows, Linux and macOS

Explore the ISO 20022 Business Model, Data Dictionary and Message Definitions in an Eclipse desktop editor built with Sirius. Trace a message to its business process, edit a draft and check the exchange in a Message Definition Report (MDR) Part 1.

[Download the Editor](https://github.com/chris-day/ISO20022-Editor/releases){ .md-button .md-button--primary }
[Illustrated PDF](UserManual.pdf){ .md-button }

## Choose a task

- **First session** — [Open a repository copy](repository.md) and [find an object](explorer.md). Press F1 inside the Editor for help with the current control.
- **Explore** — [Follow data lineage](lineage.md), [inspect class diagrams](components.md) or [compare message versions](messages.md).
- **Edit** — [Trace Credit Entry](practice.md) or [create a new process](BusinessProcess.md).
- **Review** — [Find gaps](coverage.md), [recover a draft](recovery.md) or [apply changes and save a copy](promotion.md).
- **Share** — [Go from draft to illustrated report](guide.md) and [choose an export format](reports.md).

## Credit Entry in seven forms

Bank sends Resident a BankToCustomerStatement using message definition `camt.053.001.14`. Download [models.zip from release 2.10.0](https://github.com/chris-day/ISO20022-Editor/releases/tag/2.10.0), extract it and work on a disposable copy of `ISO20022_corpus_draft_v2.4.0.iso20022`.

[Trace the recorded Credit Entry process](practice.md) first. Then recreate just the first current-account delivery in a separate draft called `CreditEntryPractice`. Leave the recorded process unchanged.

1. [Start a practice process](BusinessProcess.md)
2. [Define the two responsibilities](BusinessRole.md)
3. [Create the exchange](BusinessTransaction.md)
4. [Assign the two participants](Participant.md)
5. [Route the statement](MessageTransmission.md)
6. [Link the message definition](MessageChoreography.md)
7. [Customise a shared mode](MessageTransportMode.md)

## About this manual

Adapted from the ISO 20022 Editor illustrated manual and desktop help for 2.10.0 under [CC BY-NC 4.0](https://github.com/chris-day/ISO20022-Editor/blob/main/LICENSE). Editor 2.5.0 introduced Business Process creation and interactive Business Component and Metamodel class diagrams with inheritance, associations, multiplicities, navigation, zoom and SVG/PNG export.
