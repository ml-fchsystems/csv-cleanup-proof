from __future__ import annotations

from collections.abc import Sequence

_FIRST_NAMES: tuple[str, ...] = (
    "Ada",
    "Ben",
    "Clara",
    "Diego",
    "Elena",
    "Farah",
    "Gabe",
    "Hana",
)
_LAST_NAMES: tuple[str, ...] = (
    "Santos",
    "Reyes",
    "Cruz",
    "Bautista",
    "Mendoza",
    "Garcia",
    "Torres",
    "Lim",
)
_STAGES: tuple[str, ...] = ("Lead", "Qualified", "Proposal", "Won")
_MONTH_ABBR: tuple[str, ...] = (
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
)


def build_case_study_a_tables() -> tuple[
    tuple[list[str], list[list[str]]],
    tuple[list[str], list[list[str]]],
    tuple[list[str], list[list[str]]],
]:
    supplier_a_headers = ["SKU", "Product Name", "Updated", "Unit Price"]
    supplier_a_rows = [
        ["SKU-1001", "Canvas Tote, Large", "03/15/2026", "$1,250.00"],
        ["SKU-1002", "Ceramic Mug, Matte", "03/16/2026", "$18.50"],
        ["SKU-1003", '=HYPERLINK("http://example.invalid")', "03/17/2026", "$42.00"],
        ["SKU-1004", "Broken Date Item", "99/99/2026", "$15.00"],
        ["SKU-1005", "Ambiguous Price Item", "03/18/2026", "TBD"],
        ["", "", "", ""],
    ]

    supplier_b_headers = ["Item Code", "Product Name", "Updated", "Unit Price"]
    supplier_b_rows = [
        ["SKU-1001", "Café Tote (Dup)", "15-Mar-26", "PHP 63,900"],
        ["SKU-2001", "José Pour-Over Dripper", "16-Mar-26", "PHP 63,900"],
        ["SKU-2002", "Matcha Whisk Set", "17-Mar-26", "PHP 1,450.50"],
        ["SKU-2003", "Missing Columns Row"],
    ]

    supplier_c_headers = ["SKU", "Product Name", "Updated", "Unit Price", "Warehouse"]
    supplier_c_rows = [
        ["SKU-3001", "Thermal Flask 750ml", "2026-03-18", "₱890", "MNL-01"],
        ["SKU-3002", "Travel Grinder", "2026/03/19", "USD 65", "CEB-02"],
        ["SKU-1002", "Ceramic Mug (XLSX Dup)", "19-Mar-26", "$19.00", "MNL-01"],
    ]

    return (
        (supplier_a_headers, supplier_a_rows),
        (supplier_b_headers, supplier_b_rows),
        (supplier_c_headers, supplier_c_rows),
    )


def build_case_study_b_crm_rows(
    count: int = 10_000,
) -> tuple[list[str], list[list[str]]]:
    headers = [
        " Cust_Email ",
        "Customer Name",
        " Order Date ",
        " Deal Value ",
        " Stage ",
    ]
    rows: list[list[str]] = []
    for idx in range(1, count + 1):
        if idx % 200 == 0:
            rows.append(["", "", "", "", ""])
            continue
        if idx % 250 == 0:
            rows.append([f"badrow{idx}@example.com", "Short Row"])
            continue

        first = _FIRST_NAMES[idx % len(_FIRST_NAMES)]
        last = _LAST_NAMES[(idx // len(_FIRST_NAMES)) % len(_LAST_NAMES)]
        stage = _STAGES[idx % len(_STAGES)]

        if idx % 20 == 0:
            dup_idx = idx - 1
            dup_first = _FIRST_NAMES[dup_idx % len(_FIRST_NAMES)]
            dup_last = _LAST_NAMES[(dup_idx // len(_FIRST_NAMES)) % len(_LAST_NAMES)]
            email = f"  {dup_first.upper()}.{dup_last.upper()}.{dup_idx}@EXAMPLE.COM  "
        else:
            email = f"  {first.lower()}.{last.lower()}.{idx}@example.com  "

        month = (idx % 12) + 1
        day = (idx % 28) + 1
        if idx % 500 == 0:
            date_str = "31-Feb-26"
        elif idx % 3 == 0:
            date_str = f"{month:02d}/{day:02d}/2026"
        elif idx % 3 == 1:
            date_str = f"{day:02d}-{_MONTH_ABBR[month - 1]}-26"
        else:
            date_str = f"2026-{month:02d}-{day:02d}"

        amount = 45 + (idx % 955)
        if idx % 500 == 100:
            price_str = "PENDING"
        elif idx % 2 == 0:
            price_str = f"${amount:,}.00"
        else:
            price_str = f"PHP {amount * 58:,}"

        name_cell = f"=SUM(A{idx}:B{idx})" if idx == 7 else f" {first} {last} "
        rows.append([email, name_cell, date_str, price_str, f" {stage} "])
    return headers, rows


def _md_escape(cell: str) -> str:
    return cell.replace("|", "\\|").replace("\n", " ")


def render_markdown_table(
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    *,
    limit: int = 10,
) -> str:
    head_line = "| " + " | ".join(_md_escape(h) for h in headers) + " |"
    sep_line = "| " + " | ".join("---" for _ in headers) + " |"
    body = [
        "| " + " | ".join(_md_escape(c) for c in row) + " |" for row in rows[:limit]
    ]
    return "\n".join([head_line, sep_line, *body])
