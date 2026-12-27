# Route a Message Transmission

## Specify the delivery

Under a transaction choose Message Transmissions → Add child → Message Transmission…. Give the transmission a name and message type description. Set Sequence number. The default for a new transmission is the end of the list.

Choose Sender and one or more Receivers from the same transaction. Inspect the direction preview before saving. If a party is missing, save the draft and add the participant under this transaction, then reopen the transmission.

## Link a message

Use Add… under Message definitions to find a definition by identifier or version. A derivation is optional. If supplied, it should resolve to the intended definition. Review names and XMI IDs before replacing an existing link.

## Check ordering

One transmission to multiple receivers produces multiple deliveries with a shared sequence number. Save Draft and open Flow… or Sequence · PlantUML to check the result. To reverse the direction, correct the sender and receiver links.

## Worked example 5 of 7 · Route the opening request

Make the direction explicit. A name or a message identifier alone cannot identify the sender.

1. Under SubmitOpeningRequest choose Message Transmissions → Add child → Message Transmission…. Name it OpeningRequest. Enter “Request to open a current account.” as the message type description.

2. Keep sequence 1. Choose Applicant as Sender and add Bank under Receivers.

3. Under Message definitions choose Add… and select acmt.007.001.02 (AccountOpeningRequestV02). Save Draft.

**Check your work.** The route preview should read “1. Applicant → Bank”. If reversed, edit the two endpoint links.

![The selected message is a demo version. Use the version appropriate to your own repository.](images/MessageTransmission.png)

*The selected message is a demo version. Use the version appropriate to your own repository.*

**Next** · [Worked example 6 of 7 · Link the message definition](MessageChoreography.md)

## Related topics

- [Inspect message flow](flow.md)
- [Link a Message Choreography](MessageChoreography.md)
- [Sequence diagrams](sequence.md)
