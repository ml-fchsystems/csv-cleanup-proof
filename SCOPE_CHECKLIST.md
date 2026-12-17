# One-Page Scope & Acceptance Checklist

1. **Input Contract Lock:** Exact file count, extensions (`.csv`, `.tsv`, `.xlsx`; `.xlsm` macro files rejected), expected encodings (`UTF-8`, `UTF-8-BOM`, `Windows-1252`), and a `<= 2 GB` raw-text batch ceiling.
2. **Explicit Transformation Rules:** Locked header-rename table, ISO dates (`YYYY-MM-DD`), explicit currency parsing (`<CODE> <AMOUNT>`), and composite deduplication key + tie-breaker (`first` or `last`).
3. **Edge-Case & Quarantine Policy:** Malformed, empty, ambiguous, or duplicate records are routed to `quarantine_rows.csv` with source file/line numbers rather than guessed or silently dropped.
4. **Sample Output Sign-Off:** Client approves a 25–50 row cleaned sample and `audit_summary.md` before full batch delivery or milestone release.
5. **Revision Cap & SLA Window:** 48-hour delivery (24-hour option outside exam weeks) with a strict 2-revision cap for rule bugs reported within 48 hours; extra files or new schema columns require a scoped add-on.
