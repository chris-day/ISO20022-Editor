# Data Mapping & Lineage

## Trace a Business Process

Select Credit Entry and open Data Mapping & Lineage. Expand Credit Entry Through Current Account and its reporting transaction. Expand Bank to inspect the recorded role. Follow BankToCustomerStatement to camt.053.001.14 and expand the message fields. A parent can have no direct transactions while its children have several. Select any box to inspect Details.

## Trace a message field

Select a Business Area, Message Set, Message Definition, Message Component, Business Component, Data Type or Business Transaction. Open Data Mapping & Lineage when offered. Expand a definition into its building blocks and follow types through components and message elements.

Look for business traces, enclosing objects, mutually exclusive alternatives and previous or next versions. Follow Used by to inspect incoming references. A missing trace is a reason to inspect the source before drawing conclusions.

## Trace an exchange

Start from a transaction. Follow its transmissions or choreography to the referenced message definitions. Compare identifiers and versions, then inspect the building blocks. Use Message Flow to verify direction separately.

## Related topics

- [Messages and versions](messages.md)
- [Business model and data types](dictionary.md)
- [Inspect message flow](flow.md)
