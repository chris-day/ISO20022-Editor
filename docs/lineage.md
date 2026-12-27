# Data Mapping & Lineage

## Trace a Business Process

Select a Business Process and open Data Mapping & Lineage. Expand an included or extended process to follow its own transactions. For example, start at BankAccountManagement and expand AccountOpening, then Straight opening process. Expand participants to see recorded roles, or follow a transmission or choreography to its linked message definitions and fields. A parent can have no direct transactions while its children have several. Select a box to inspect Details. Missing links are never inferred from names.

## Trace a message field

Select a Business Area, Message Set, Message Definition, Message Component, Business Component, Data Type or Business Transaction. Open Data Mapping & Lineage when offered. Expand a definition into its building blocks and follow types through components and message elements.

Look for business traces, enclosing objects, mutually exclusive alternatives and previous or next versions. Follow Used by to inspect incoming references. A missing trace is a reason to inspect the source before drawing conclusions.

## Trace an exchange

Start from a transaction. Follow its transmissions or choreography to the referenced message definitions. Compare identifiers and versions, then inspect the building blocks. Use Message Flow to verify direction separately.

## Related topics

- [Messages and versions](messages.md)
- [Business model and data types](dictionary.md)
- [Inspect message flow](flow.md)
