# One-Page Scope & Acceptance Checklist

1. **Input Contract Lock:** Exact file count, extensions (`.csv`, `.tsv`, `.xlsx` including named/multi-sheet `--sheet` / `--all-sheets`; `.xlsm` macro files rejected), expected encodings (`UTF-8`, `UTF-8-BOM`, `Windows-1252`), and batch ceiling: `<= 100 MB` single-pass in-memory or up to **`<= 2 GB` in `--streaming` O(1)-RAM mode** (benchmarked on WSL2 ext4 12 GB RAM cap: 250k rows / 13.9 MB at `28.5 MB` max RSS and `1.0 MB` Python peak).
2. **Explicit Transformation Rules:** Locked declarative `job.toml` spec (`--spec`), header-rename table, ISO dates (`YYYY-MM-DD`, including Excel serial dates), explicit currency parsing (`<CODE> <AMOUNT>`), and composite deduplication key + column/order tie-breaker (e.g., latest `updated_at`, then `first`).
3. **Edge-Case & Quarantine Policy:** Malformed, empty, ambiguous, or duplicate records are routed to `quarantine_rows.csv` with source file/tab/line numbers rather than guessed or silently dropped.
4. **Sample Output Sign-Off:** Client approves a generated 25–50 row cleaned sample (`--sample-csv`) and `audit_summary.md` before full batch delivery or milestone release.
5. **Revision Cap & SLA Window:** 48-hour delivery (24-hour option outside exam weeks) with a strict 2-revision cap for rule bugs reported within 48 hours; extra files or new schema columns require a scoped add-on.
