# Activity diagrams

Select a Business Transaction and choose Activity · PlantUML. Read the steps from start to finish. Each transmission becomes a send step and a receive step. The diagram follows recorded exchanges. It cannot infer additional decisions or business rules.

A receive step marked unordered groups several recipients of the same transmission. A missing sender or receiver warrants inspection in Flow…. If the sequence is wrong, correct the transmission order. Check Sequence · PlantUML to see the result against participant lifelines.

![The current-account branch starts with a bank statement and ends with a status advice.](images/activity.png)

*The current-account branch starts with a bank statement and ends with a status advice.*

## Related topics

- [Route a Message Transmission](MessageTransmission.md)
- [Inspect message flow](flow.md)
- [PlantUML, zoom and export](diagrams.md)
