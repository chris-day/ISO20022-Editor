# Participants and occurrence bounds

Select Participant Trace or Participant Trace - Plant UML. Follow the plays line from the selected participant to its recorded role, then read the process ovals. The legend distinguishes the owning process from those traced through transactions. A missing link is shown explicitly. Select a name to inspect it. The PlantUML tab supports zoom and SVG and PNG export.

Expand a Business Transaction and right-click Participants → Add child → Participant…. Enter a name and choose the Business role by name and owner. A participant belongs to its transaction. A role can be traced by several participants.

## Create a role while editing

Choose New Business Role… in the participant form. Save the nested role to return to the participant. Verify the selected role before saving. Cancelling the participant leaves the saved role in the process draft.

## Set occurrences

Use whole numbers. For exactly one participant, enter 1 for both minimum and maximum. For an optional participant use 0 and 1. Choose Unbounded when the upper limit is open. A finite maximum must be at least the minimum.

Inspect Participants and Their Roles or Participant Trace Coverage. A missing role trace needs a link to a suitable role, even if the two names already match.

## Worked example 4 of 7 · Assign the two participants

Create one sender and one receiver. Each participant has a role and belongs to SubmitOpeningRequest.

1. Right-click Participants → Add child → Participant…. Name the sender Applicant and describe the customer who submits the request.

2. Choose OpeningRequester under Business role. Check the AccountOpeningPractice owner. Set both occurrence bounds to 1 and leave Unbounded clear. Choose Save & Add Another.

3. Name the receiver Bank. Choose OpeningProvider, enter 1 for both bounds, then choose Save Draft.

**Check your work.** The Participants folder should show Applicant and Bank. Verify their respective roles before creating the transmission.

![A minimum and maximum of 1 means the applicant participates exactly once.](images/Participant.png)

*A minimum and maximum of 1 means the applicant participates exactly once.*

**Next** · [Worked example 5 of 7 · Route the opening request](MessageTransmission.md)

## Related topics

- [Add or assign a Business Role](BusinessRole.md)
- [Create a Business Transaction](BusinessTransaction.md)
- [Route a Message Transmission](MessageTransmission.md)
