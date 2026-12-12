# Loqta Modah Style — Fashion Lead Agent

Purpose: prepare up to 10 clothing-store prospects per daily cycle across Cairo, Alexandria, and Lower Egypt; organize verified public information in Excel; and prepare Arabic draft sales messages about WhatsApp/Instagram reply automation.

## Current status and limits
- The workflow processes records entered in data/leads.csv; it does not independently discover or verify businesses yet.
- It generates an Excel workbook with a summary, master list, and a detail sheet for each prospect.
- GitHub Actions runs daily at 07:00 UTC and can be started manually. Scheduled runs can be delayed by GitHub.
- The workbook is uploaded as a GitHub Actions artifact for download; email delivery is not configured.
- Each run also writes a JSON execution record with run/attempt identifiers, build and verification outcomes, source/report hashes, prospect count when readable, and an explicit `outreach_sent: false`; the log is uploaded as a separate 90-day artifact.
- No WhatsApp, Instagram, email, or phone outreach is sent. Drafts require your explicit approval.
- No changes are made to the separate Lovable app, and nothing is deployed there.

## Use
GitHub → Actions → Daily Loqta Modah Lead Report → Run workflow. Download the workbook from Artifacts.

Add researched records to data/leads.csv. Unknown details must remain blank; do not guess contact details, ratings, or store features. See AGENT_RULES.md for research and approval rules.

## Next integration
An approved business-research source must be connected and tested before claiming automated daily prospect discovery. Email delivery requires a separately approved, available email integration.