# Route a Message Transmission

## Specify the delivery

Under a transaction choose Message Transmissions → Add child → Message Transmission…. Give the transmission a name and message type description. Set Sequence number. The default for a new transmission is the end of the list.

Choose Sender and one or more Receivers from the same transaction. Inspect the direction preview before saving. If a party is missing, save the draft and add the participant under this transaction, then reopen the transmission.

## Link a message

Use Add… under Message definitions to find a definition by identifier or version. A derivation is optional. If supplied, it should resolve to the intended definition. Review names and XMI IDs before replacing an existing link.

## Check ordering

One transmission to multiple receivers produces multiple deliveries with a shared sequence number. Save Draft and open Flow… or Sequence · PlantUML to check the result. To reverse the direction, correct the sender and receiver links.

## Worked example 5 of 7 · Route the statement

Make the direction explicit. A name or a message identifier alone cannot identify the sender.

1. Under ReportCurrentAccountCredit choose Message Transmissions → Add child → Message Transmission…. Name it BankToCustomerStatement. Enter “The bank reports the incoming payment.” as Definition and “Statement reporting a credit.” as Message Type Description.

2. Keep sequence 1. Choose Bank as Sender and add Resident under Receivers.

3. Under Message definitions choose Add… and select camt.053.001.14 (BankToCustomerStatementV14). Save Draft.

**Check your work.** The route preview should read “1. Bank → Resident”. If reversed, edit the two endpoint links.

![Use the version linked to the first recorded transmission, BankToCustomerStatementV14.](images/MessageTransmission.png)

*Use the version linked to the first recorded transmission, BankToCustomerStatementV14.*

**Next** · [Worked example 6 of 7 · Link the message definition](MessageChoreography.md)

## Related topics

- [Inspect message flow](flow.md)
- [Link a Message Choreography](MessageChoreography.md)
- [Sequence diagrams](sequence.md)
