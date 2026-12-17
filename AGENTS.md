# AGENTS.md (`csv-cleanup-proof`)

- Pure Core Rule: Keep `src/csv_cleanup_proof/core/` deterministic and free of OS, filesystem, `random`, `datetime`, and subprocess side effects.
- Synthetic Data Only: Never commit real client files or real PII; all fixtures in `case_studies/` are synthetic (`@example.com`).
- Gate Command: `uv run ruff check . && uv run ruff format --check . && uv run mypy --strict src tests && uv run pytest -q`
