# Troubleshooting and recovery

## Add child is missing

Use the owning folder in the Business Processes tab. For a process use the top-level Business Processes folder. For a role use Business Roles beneath a process. For a participant use Participants beneath a transaction. A global list, search result or reverse reference may be read-only.

## Draft missing or in conflict

Check the active repository path and workspace. Expand the owning folder and wait for the draft to load. A changed source can conflict with the saved revision. Preserve both files and the workspace. Compare the displayed differences. Reopen the unchanged source at its original path if available, or start from a separate copy and reconcile the intended changes manually.

## Promotion or export unavailable

Check Confirm process scope, Unknown and Gaps. Look for unresolved references, missing role assignments and invalid participant bounds. Promotion also requires eligible changes. Complete export needs the current applied changes saved. Use Draft HTML… while work is incomplete.

## Preview looks wrong

Check the selected object, the source versus draft and the focus list. Choose Refresh and Fit. For a missing arrow check both endpoint links. For crowded labels focus a neighbour and use SVG. If navigation in an image is unavailable, look for Go to object.

## F1 opens another tool

Focus the Editor tree, form or review control first. Use Help → Help for Current View in the main window. The printable guide is also available as guide.html in the distribution’s Help folder.

## One transport setting is missing

To reproduce this warning, clear Maximum Clock Variation on the private copy in step 7. Restore “5 seconds” and set Message Delivery Window to “60 seconds”. Save the form and check the dashboard again. Choose real values only from the applicable business requirements.

## Diagnose a missing transport setting

In the copied mode, look between delay and size for the blank Maximum Clock Variation field. A count of one indicates a missing applicable setting.

![Timing and size shows one missing field. The copied mode still needs a Maximum Clock Variation.](images/recovery.png)

*Timing and size shows one missing field. The copied mode still needs a Maximum Clock Variation.*

After entering the training values, choose **Save Draft** and confirm that Timing and size reports zero missing settings. [Compare the completed mode](MessageTransportMode.md).

## Related topics

- [Save, resume and discard drafts](drafts.md)
- [MDR Part 1 completeness](coverage.md)
- [Export an illustrated report](reports.md)
