# Lead CSV Data Dictionary

The current workflow processes `data/leads.csv`; it does not independently discover or verify businesses. A generated workbook is only as reliable as the input records.

## Field guidance
Use the existing CSV header as the source of truth until a separately reviewed schema migration is approved. For each record, preserve:
- Business/store name and location
- Public source URL and date checked
- Public business contact route, only when evidenced by the source
- Research status and evidence notes
- Fit rationale and confidence
- Draft status, which must remain NOT APPROVED TO SEND until exact-message approval

## Data quality rules
1. Do not fabricate missing values; leave unknown fields blank.
2. Distinguish a store's official page from an aggregator or unverified directory.
3. Do not infer WhatsApp numbers, email addresses, ratings, features, or decision-maker identities.
4. Deduplicate carefully; different branches may be separate prospects when evidence supports it.
5. Keep source URL and date checked with each researched record.
6. Treat workbook generation as formatting/reporting, not proof that lead discovery occurred.

## Operating boundary
No WhatsApp, Instagram, email, phone, or other outreach is sent by this workflow. No separate Lovable app is changed or deployed. Any future discovery integration requires source review and separate approval.