# Pipeline Status and Operating Limits

## Verified repository behavior

Based on the current repository files:
- `data/leads.csv` is the input source for store records.
- `scripts/build_report.py` normalizes and deduplicates supplied rows, caps the report at 10 records, creates an Excel workbook, and includes draft messages.
- `.github/workflows/daily-lead-report.yml` supports a scheduled GitHub Actions run, manual dispatch, and selected file-change triggers; it uploads the workbook as an artifact.
- The workflow has read-only repository content permission and does not configure email delivery or send outreach.
- The current process does not independently discover stores from the web or verify source details.

These are file-level observations, not a claim that a current run succeeded. Check Actions run history and its artifact before reporting runtime success.

## Required status labels

- `DOCUMENTED`: behavior visible in repository files.
- `RUN_VERIFIED`: a specific run completed and its logs/artifact were checked.
- `NOT_TESTED`: no confirming test evidence is available.
- `BLOCKED`: a dependency or failure prevents the step.
- `UNKNOWN`: evidence is insufficient.

## Safe next validation steps

1. Inspect the latest workflow run and confirm its conclusion and artifact.
2. Test the report builder with a small, clearly labeled sample dataset, including duplicate and blank-field cases.
3. Validate source URL, checked date, verification status, and duplicate handling in a review checklist.
4. Review generated draft text for unsupported claims before any future approval request.
5. Evaluate a business-research source only after the owner approves the source and access method; do not add a scraper or external integration by assumption.

## Prohibited claims without evidence

Do not claim automated daily discovery, verified prospect quality, successful delivery, replies, meetings, or revenue unless the relevant evidence exists. A scheduled workflow run only proves the configured workflow ran, not that fresh leads were discovered.
