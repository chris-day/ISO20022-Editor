# Create a Business Transaction

Under a process, right-click Business Transactions → Add child → Business Transaction…. Name and describe the interaction. Choose an appropriate transport mode. If you choose Create mode… while adding a transaction, the Editor first offers to save the transaction draft.

## Build the exchange

1. Save the transaction, then expand its row. Add the participants and link them to their roles.

2. Add transmissions in business order. Assign a sender and one or more receivers to each. Use the transaction’s Message Flow to check direction.

3. Link a choreography where applicable. Check the transaction’s participants, role traces and exchange coverage in the review.

## Subtransactions

Expand Subtransactions (optional) to choose eligible child transactions. A transaction cannot be its own ancestor. Resolve an existing parent relationship explicitly before attempting reassignment.

## Worked example 3 of 7 · Create the exchange

A transaction holds the participants and the ordered deliveries. Start with a mode that already exists in the demo.

1. Under AccountOpeningPractice, right-click Business Transactions. Choose Add child → Business Transaction…. Enter SubmitOpeningRequest.

2. Set Definition to “The applicant delivers the opening request to the bank.” Under Message transport mode choose Choose…, filter for Active Mode and select it.

3. Leave Subtransactions empty and choose Save Draft. This example uses a single transaction. The mode will be customised in step 7.

**Check your work.** Expand SubmitOpeningRequest. Look for Participants, Message Transmissions, Message Choreographies and Message Transport Mode.

![The transaction starts with zero participants and transmissions. Both will be added next.](images/BusinessTransaction.png)

*The transaction starts with zero participants and transmissions. Both will be added next.*

**Next** · [Worked example 4 of 7 · Assign the two participants](Participant.md)

## Related topics

- [Participants and occurrence bounds](Participant.md)
- [Route a Message Transmission](MessageTransmission.md)
- [Choose a transport mode](MessageTransportMode.md)
