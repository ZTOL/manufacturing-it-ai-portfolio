# Manufacturing IT & Applied AI Portfolio

**Gary Z (ZTOL) · Independent IT & AI Solutions Consultant**

I help businesses connect fragmented systems, improve data quality, and turn operational data into useful decisions. My background spans 18+ years in enterprise IT, manufacturing systems, digital transformation, and applied AI workflows.

## Hands-on demonstrations

| Example | What you can try | Deliverable |
| --- | --- | --- |
| ERP/MES data integration | Resolve source-system item codes, validate production events, identify duplicates, compare accepted quantity with ERP orders | Reconciliation report and exception list |
| Operational data analysis | Compare plan versus accepted quantity and see shortage or excess by order | Order-level reconciliation |
| AI-assisted operations brief | Build a structured, evidence-based summary of the validated results and outstanding exceptions | Draft operations brief for human review |

### Run the demo

1. Download or clone the repository and open `integration-lab.html` in a modern browser. No server, account, or API key is needed.
2. Use **Sample CSV** to download input templates, then **Import CSV** to load ERP orders, item mappings, or MES events. The UTF-8 comma-delimited CSV files must use the indicated column headers; the demo also supports direct JSON editing.
3. Click **Reconcile data**, review the output, then edit a source item alias in the mapping JSON or change a production quantity and run again.
4. Export the order-level and exception reports as Excel-readable CSV files, export the combined JSON report, or generate an operations brief.

For a reproducible command-line implementation, run `python reconcile.py` or `python reconcile.py --self-test`. Python 3.9+ and the standard library are sufficient.

## Integration approach

```mermaid
flowchart LR
  ERP["ERP order and item master"] --> Map["Normalize and map keys"]
  MES["MES production events"] --> Map
  Map --> Validate["Validate and deduplicate"]
  Validate --> Reconcile["Reconcile by order"]
  Reconcile --> Report["Exceptions and brief"]
```

## Services

- Data integration, API/interface requirements, ETL mapping, master data and migration support
- ERP/MES workflows, reconciliation, dashboards, acceptance testing and implementation planning
- AI workflow consulting, knowledge-base design and human-reviewed business automation
- Microsoft 365 and enterprise collaboration

## Important scope notes

All records in these demos are synthetic. The examples are independently prepared portfolio prototypes, not former employers’ production code, customer records, or live integrations. The operations brief is generated with deterministic templates; it does not call an LLM. Production implementation would require connected systems, authentication, monitoring, access control and testing against authorized data.

Profile copy for review: [PROFILE-DRAFT.md](PROFILE-DRAFT.md).
