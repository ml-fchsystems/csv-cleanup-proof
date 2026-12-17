# Deterministic Pre-Delivery Check Loop

1. **Isolate Job Workspace:** Run client files inside a disposable WSL2 ext4 directory outside any Git repository (`uv` + Python 3.14).
2. **Run `tidycsv` + Row-Conservation Check:** Verify `Input Rows == Clean Output Rows + Quarantined Rows + Logged Duplicates` (`PASS` in `audit_summary.md`).
3. **Pass `code-inspector-v3` (6/6 Checks):** Gate any job-specific script/config under `ast_guard`, `harness_registry`, `ruff`, `mypy --strict`, `pytest`, and `gitleaks`.
4. **Sanitize & Schedule Purge:** Enable `--sanitize-formulas` (`=`, `+`, `-`, `@`), deliver `clean.csv` + `quarantine_rows.csv` + `audit_summary.md`, never open raw client files in Windows Excel, and purge raw inputs 7 days after sign-off.
