import zipfile
from pathlib import Path

from csv_cleanup_proof.adapters.build_pack import write_minimal_xlsx
from csv_cleanup_proof.core.generators import (
    build_case_study_a_tables,
    build_case_study_b_crm_rows,
    render_markdown_table,
)


def test_case_study_a_has_three_messy_supplier_tables() -> None:
    (a_h, a_rows), (b_h, b_rows), (c_h, c_rows) = build_case_study_a_tables()
    assert a_h[0] == "SKU"
    assert b_h[0] == "Item Code"
    assert c_h[-1] == "Warehouse"
    assert len(a_rows) + len(b_rows) + len(c_rows) == 13


def test_case_study_b_is_deterministic_10k_rows() -> None:
    h1, rows1 = build_case_study_b_crm_rows(10_000)
    h2, rows2 = build_case_study_b_crm_rows(10_000)
    assert h1 == h2
    assert rows1 == rows2
    assert len(rows1) == 10_000
    assert rows1[6][1].startswith("=SUM(")


def test_render_markdown_table_respects_limit() -> None:
    md = render_markdown_table(["a", "b"], [["1", "x|y"], ["2", "z"]], limit=1)
    lines = md.splitlines()
    assert len(lines) == 3
    assert "x\\|y" in lines[2]


def test_write_minimal_xlsx_creates_valid_sheet_archive(tmp_path: Path) -> None:
    out = tmp_path / "sheet.xlsx"
    write_minimal_xlsx(out, ["SKU", "Price"], [["A1", "₱100"]])
    with zipfile.ZipFile(out, "r") as zf:
        assert "xl/worksheets/sheet1.xml" in zf.namelist()
        xml = zf.read("xl/worksheets/sheet1.xml").decode("utf-8")
        assert "₱100" in xml


def test_case_study_b_contains_case_drifted_duplicate_emails() -> None:
    _, rows = build_case_study_b_crm_rows(10_000)
    emails = [r[0].strip().casefold() for r in rows if len(r) == 5 and r[0].strip()]
    dup_count = len(emails) - len(set(emails))
    assert dup_count >= 400
