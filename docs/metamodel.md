# Metamodel and Ecore

In UML Model, select Show all details to inspect inherited members, operations, references and enumeration values. Clear it to restore the original layout. In Class Diagram · PlantUML, Show member attributes is independent. Use Show members in the diagram menu for operations and enumeration literals too.

Open the Metamodel tab. No business repository is needed. Choose ISO20022_FullOverview for the complete schema, ISO20022_DataDictionary for dictionary types, ISO20022_MessageStructure for message structures or ISO20022_BusinessProcess for process concepts.

## Compare the two views

UML Model shows the Sirius representation. Class Diagram · PlantUML uses the same classifier selection. The packaged Ecore supplies classes, abstract classes, interfaces, enumerations, declared attributes, references, bounds and generalisations.

## Inspect a classifier

Choose BusinessProcess in the business-process view, for example. The focus list limits the view to the classifier and direct neighbours within the projection. All classifiers restores the overview. Follow a class label to inspect its definition.

A containment diamond denotes ownership. An unpaired containment reference shows 0..1 (container) at the owner end. Other unrecorded inverses have no multiplicity label. A hidden classifier may simply be outside this projection. Try Full Overview.

![The BusinessAssociationEnd classifier and its direct neighbours in the Data Dictionary projection.](images/metamodel.png)

*The BusinessAssociationEnd classifier and its direct neighbours in the Data Dictionary projection.*

## Related topics

- [Business Component class diagrams](components.md)
- [PlantUML, zoom and export](diagrams.md)
- [Sirius views, tables and printing](sirius.md)
