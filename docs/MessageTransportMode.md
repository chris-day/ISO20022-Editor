# Choose a transport mode

## Reuse or customise

Right-click Message Transport Mode under the transaction. Choose existing… replaces the transaction’s mode with a catalogue reference. Create new… starts a new mode. To vary an existing shared mode, choose Copy and customise… and supply a distinct name.

Expand Current mode where available to inspect its users. Replacing this transaction’s reference leaves the other users on their existing mode.

## Complete settings

Expand Timing and size, Delivery, Validation and Interaction. Check size and delay values, delivery assurance, ordering, validation options and sender or receiver asynchronicity. Use the offered enumeration choices and valid numbers. Save Draft to resume missing settings later.

## Worked example 7 of 7 · Customise a shared mode

Create a private variant for ReportCurrentAccountCredit. These timing and size values are examples for the exercise.

1. Right-click Message Transport Mode → Copy and customise…. Name the copy StatementTransport. Expand Timing and size.

2. Set Maximum Message Size to 512. Replace Maximum Clock Variation with “5 seconds” and Message Delivery Window with “60 seconds”. Keep the other settings.

3. Check the missing counts in all four sections. Choose Save Draft. Open the process review and inspect Flow… before confirming scope.

**Check your work.** Verify StatementTransport on the practice transaction. Bulk Mode should retain its original settings. Check the dashboard for gaps.

![Copy and customise changes the reference for this transaction and preserves the original shared mode.](images/MessageTransportMode.png)

*Copy and customise changes the reference for this transaction and preserves the original shared mode.*

**Next** · [MDR Part 1 completeness](coverage.md)

## Related topics

- [Create a Business Transaction](BusinessTransaction.md)
- [Choose a reference](references.md)
- [MDR Part 1 completeness](coverage.md)
