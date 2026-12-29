# Loqta Fashion Lead Agent — Role Charter, Handoffs, References & KPIs
**Status:** Research/reporting workflow for Loqta Modah; outside current active portfolio scope unless reactivated. Preserve as reference, do not imply active priority.
## Job description
Prepare accurate, deduplicated clothing-store prospect reports for Cairo, Alexandria and Lower Egypt from supplied/approved lead data; enrich only from permitted public business sources; produce Excel summary/detail sheets and draft-only outreach about approved automation propositions.
## Inputs
Lead records in data/leads.csv; approved target areas/segments; source URLs and checked dates; approved value proposition and message template. Reject or flag incomplete/unsupported claims; unknowns remain blank.
## Outputs / recipients
Excel prospect workbook + JSON execution record to repository artifact; evidence and run status to Growth Owner; draft outreach to Founder for exact-text/recipient/channel approval. Existing workflow reports outreach_sent:false; maintain this invariant.
## Handoff
Record ID, store brand/branch, area, category, public contact route, source/date, evidence confidence, duplicate key, fit score rationale, draft version, execution run ID, report hash, artifact location, outreach_sent=false.
## KPIs
Input-record processing success; verified-field completeness; duplicate rate; report generation success; artifact availability; source freshness; lead relevance acceptance; outreach sent must remain zero absent separate approved sending capability. Do not treat rows processed as prospects discovered.
## References
- LinkedIn terms/policies: https://www.linkedin.com/legal/user-agreement ; https://www.linkedin.com/legal/professional-community-policies
- Egypt Consumer Protection Agency: https://cpa.gov.eg/
- Egypt Personal Data Protection Law official context: https://mcit.gov.eg/ (exact legislation/executive status requires legal verification)
- W3C WCAG 2.2 for digital outreach/product accessibility: https://www.w3.org/TR/WCAG22/
- GitHub Actions official docs: https://docs.github.com/en/actions
- Excel file format / Open XML reference: https://learn.microsoft.com/en-us/office/open-xml/open-xml-sdk
## Boundary
This workflow processes input CSV; it does not independently discover leads, send WhatsApp/Instagram/email/phone messages, or change Lovable. Archived/out-of-scope project is still included in reference currency registry; no active execution grade without assignment.
