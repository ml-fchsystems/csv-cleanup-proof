# csv-cleanup-proof

[![CI](https://github.com/ml-fchsystems/csv-cleanup-proof/actions/workflows/ci.yml/badge.svg)](https://github.com/ml-fchsystems/csv-cleanup-proof/actions/workflows/ci.yml)

Deterministic before/after proof pack for Level 1 CSV & spreadsheet remediation (powered by `tidycsv` and verified with `code-inspector-v3`).

## Delivery Pack Artifacts

- **Case Study A (Multi-Export Retail/Shopify SKU Merge):** `case_studies/case_a_shopify_inventory/` — merges UTF-8 CSV, Windows-1252 CSV, and `.xlsx` supplier sheets with header aliasing, ISO dates, currency normalization, SKU deduplication, formula neutralization, and row-conservation audit.
  - Run result: `valid=7 quarantined=4 duplicates=2 encoding=utf-8,cp1252,xlsx` (56 ms incl. `uv` startup)
- **Case Study B (10,000-Row CRM Deduplication & Schema Validation):** `case_studies/case_b_crm_10k/` — normalizes 10,000 synthetic CRM rows with dirty headers, casing drift, mixed dates/currencies, duplicates, and malformed rows.
  - Run result: `valid=9480 quarantined=90 duplicates=430 encoding=utf-8` (132 ms incl. `uv` startup)
- **Scope & Acceptance Checklist:** [`SCOPE_CHECKLIST.md`](SCOPE_CHECKLIST.md)
- **Pre-Delivery Check Loop:** [`PRE_DELIVERY_CHECKLIST.md`](PRE_DELIVERY_CHECKLIST.md)

## Observed WSL2 ext4 Benchmark (`tidycsv` @ `3a543eb`, 12 GB RAM Cap)

| Rows | Raw CSV | Wall Time | Python Peak (`tracemalloc`) | Max RSS | Row Conservation |
| ---: | ---: | ---: | ---: | ---: | :---: |
| 10,000 | 0.5 MB | 0.38s | 6.4 MB | 37.3 MB | `PASS` |
| 100,000 | 5.4 MB | 3.89s | 63.8 MB | 237.3 MB | `PASS` |
| 250,000 (in-memory) | 13.9 MB | 10.23s | 159.9 MB | 560.5 MB | `PASS` |
| 250,000 (`--streaming` SQLite) | 13.9 MB | 16.79s | 1.0 MB | 28.5 MB | `PASS` |

Verified ceilings: `<= 100 MB` in-memory or `<= 2 GB` in `--streaming` O(1)-RAM mode (`28.5 MB` max RSS).

## Case Study B — 10-Row Before / After Preview

### Before (Raw Input — First 10 Rows)

|  Cust_Email  | Customer Name |  Order Date  |  Deal Value  |  Stage  |
| --- | --- | --- | --- | --- |
|   ben.santos.1@example.com   |  Ben Santos  | 02-Feb-26 | PHP 2,668 |  Qualified  |
|   clara.santos.2@example.com   |  Clara Santos  | 2026-03-03 | $47.00 |  Proposal  |
|   diego.santos.3@example.com   |  Diego Santos  | 04/04/2026 | PHP 2,784 |  Won  |
|   elena.santos.4@example.com   |  Elena Santos  | 05-May-26 | $49.00 |  Lead  |
|   farah.santos.5@example.com   |  Farah Santos  | 2026-06-06 | PHP 2,900 |  Qualified  |
|   gabe.santos.6@example.com   |  Gabe Santos  | 07/07/2026 | $51.00 |  Proposal  |
|   hana.santos.7@example.com   | =SUM(A7:B7) | 08-Aug-26 | PHP 3,016 |  Won  |
|   ada.reyes.8@example.com   |  Ada Reyes  | 2026-09-09 | $53.00 |  Lead  |
|   ben.reyes.9@example.com   |  Ben Reyes  | 10/10/2026 | PHP 3,132 |  Qualified  |
|   clara.reyes.10@example.com   |  Clara Reyes  | 11-Nov-26 | $55.00 |  Proposal  |

### After (Cleaned Output — First 10 Rows)

| customer_email | customer_name | order_date | deal_value | stage |
| --- | --- | --- | --- | --- |
| ben.santos.1@example.com | Ben Santos | 2026-02-02 | PHP 2668.00 | Qualified |
| clara.santos.2@example.com | Clara Santos | 2026-03-03 | USD 47.00 | Proposal |
| diego.santos.3@example.com | Diego Santos | 2026-04-04 | PHP 2784.00 | Won |
| elena.santos.4@example.com | Elena Santos | 2026-05-05 | USD 49.00 | Lead |
| farah.santos.5@example.com | Farah Santos | 2026-06-06 | PHP 2900.00 | Qualified |
| gabe.santos.6@example.com | Gabe Santos | 2026-07-07 | USD 51.00 | Proposal |
| hana.santos.7@example.com | '=SUM(A7:B7) | 2026-08-08 | PHP 3016.00 | Won |
| ada.reyes.8@example.com | Ada Reyes | 2026-09-09 | USD 53.00 | Lead |
| ben.reyes.9@example.com | Ben Reyes | 2026-10-10 | PHP 3132.00 | Qualified |
| clara.reyes.10@example.com | Clara Reyes | 2026-11-11 | USD 55.00 | Proposal |
