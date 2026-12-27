# Business Component class diagrams

Select Show member attributes for declared attribute names, types and multiplicities. Clear it to return to compact mode. SVG and PNG capture the current view.

Select Business Model → Business Components → a component. Use Business Elements for its members, Relationships for its Sirius view and Class Diagram · PlantUML for the generated class diagram.

## Read the notation

Right-click the diagram for Show members or Hide members. Members start hidden. Copy as PlantUML text and Copy as Image include the current legend and focus. The tinted class is the selection. Its attribute rows show recorded types and occurrence bounds. A hollow triangle points to the supertype. Follow the line in reverse to find a subtype. Inheritance has no multiplicity.

Each association uses the BusinessAssociationEnd and its paired opposite where available. Role names are listed in source-end then target-end order. Read the multiplicity next to the corresponding class. A diamond indicates aggregation or composition.

`1` means exactly one, `0..1` means optional, `0..*` means zero or more and `1..*` means one or more. A one-way arrow has no recorded inverse. An explicit `0..*` remains visible.

## Focus a relationship

Choose one related component in the drop-down to reduce crossings, then select All related components to restore the overview. For example, if present, select ReportingService and focus ContactPoint to inspect ReportingChannel. Export captures the current focus.

![ReportingService inherits from AccountService and links to ContactPoint and InvestmentAccountService.](images/components.png)

*ReportingService inherits from AccountService and links to ContactPoint and InvestmentAccountService.*

## Related topics

- [Business model and data types](dictionary.md)
- [PlantUML, zoom and export](diagrams.md)
- [Metamodel and Ecore](metamodel.md)
