# Inspect message flow

## Check every delivery

In the Part 1 review choose Flow…. Select All transactions or one transaction. Compare the sequence number, sender, transmission, receiver and definition IDs. Receivers of the same transmission share its number. The order among receivers does not express timing.

Double-click a row to inspect the sending side. Use Inspect receive for the particular receiver. Check the object ID when two deliveries share a label. Correct missing endpoints before relying on a diagram.

## Compare with source

Embedded source flow and Native source flow show the original Sirius transaction where available. The review reflects the working draft. After saving a new model copy, open it to see applied changes in the source views.

![The practice delivery follows sequence 1 from Applicant to Bank. The final column contains the message definition ID.](images/flow.png)

*The practice delivery follows sequence 1 from Applicant to Bank. The final column contains the message definition ID.*

## Related topics

- [Route a Message Transmission](MessageTransmission.md)
- [Sequence diagrams](sequence.md)
- [Communication diagrams](communication.md)
