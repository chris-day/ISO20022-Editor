# Link a Message Choreography

A choreography groups message definitions for a transaction. Expand the transaction’s Message Choreographies folder. Use Add child → Message Choreography… for a new entry, or Link existing… to choose an unassigned choreography. Entries already assigned elsewhere are available for inspection where shown.

## Check membership

Use Add… to select the intended message definitions. Verify their identifiers and versions. Open definition inspects the selected model object. Remove link removes a reference from the selection. Save the draft to retain changes.

## Check sequence separately

The definition collection is unordered. Sort display changes the list presentation. The read-only sequence comes from the transaction’s ordered message transmissions. Change their positions to correct the business order.

## Worked example 6 of 7 · Link the message definition

The choreography records definition membership. The ordered transmissions determine the exchange sequence.

1. Right-click Message Choreographies → Add child → Message Choreography…. Enter StatementExchange.

2. Describe the group as “The message definition used to report the credit.” Choose Add… in Message definitions and select camt.053.001.14.

3. Use Open definition if needed to check BankToCustomerStatementV14. Return to the form. Verify that the sequence lists BankToCustomerStatement at position 1. Choose Save Draft.

**Check your work.** Reopen StatementExchange. Its definition list should contain one entry. Sort display will not change the transaction order.

![Membership is editable. The transaction sequence at the bottom is read-only.](images/MessageChoreography.png)

*Membership is editable. The transaction sequence at the bottom is read-only.*

**Next** · [Worked example 7 of 7 · Customise a shared mode](MessageTransportMode.md)

## Related topics

- [Route a Message Transmission](MessageTransmission.md)
- [Messages and versions](messages.md)
- [Choose a reference](references.md)
- [Next exercise · Customise a shared mode](MessageTransportMode.md)
