"""The Baseline's regex rules. OCR lines marked with a number come from that `dev_train` photo, if no split is named."""

import pytest

from baseline.fields import find_date, find_total


def total(text: str) -> str | None:
    match = find_total(text)
    return match and match.text


@pytest.mark.parametrize(
    "label",
    ["GRAND TOTAL", "TOTAL DUE", "AMOUNT DUE", "TOTAL PAYABLE", "TOTAL BAYAR", "TOTAL", "JUMLAH", "JUMLAH TOTAL", "Total.", "***TOTAL"],
)
def test_total_labels(label: str):
    assert total(f"Kopi 1 18.000\n{label} 45.500\nCASH 50.000") == "45.500"


@pytest.mark.parametrize(
    "line",
    [
        "SUBTOTAL 40.000",
        "Sub Total 40.000",
        "a8 SUB. TOTAL 49,091 3.5.",  # 464
        ": Subtota| 30, 000",  # 76
        "| Sbtotal 28.000 N a",  # 520
        "SUBTTL 332,000",
        "TAX 4.000",
        "TOTAL TAX 4.000",
        "PPN 4.000",
        "SERVICE CHARGE 2.000",
        "TOTAL SERVICE 2.000",
        "CASH 50.000",
        "TUNAI 50.000",
        "TOTAL TUNAI 50.000",
        "CHANGE 4.500",
        "CHANGE DUE 22,000",  # 723
        "KEMBALI 4.500",
        "DISCOUNT 1.000",
        "TOTAL DISKON 1.000",
        "Total Item: 600",
        "TOTAL QTY 100 ITEM",
        "Jumlah Item 100",
        "a AMOUNT 21,636",  # 203, the tax amount
        "Totally fresh 12.000",
        "Tota Item: 600",  # version 2: also after a damaged label
        "OTA QTY 100",
        "Tota) PCS 120",
        "Otal Item: 600",
        "TOTA1 ITEM 600",
        "T0TAL QTY 100",
        "Sub Tota 56,000",
        "Nota 12345",  # the label must start a word
        "Kota 25.000",
        "Otak-otak 25.000",
        "Tama 21,000",  # dev_validation/30: too close to ordinary words, such as `Tahu`
        "Tome 45,500",  # dev_validation/0
    ],
)
def test_lines_that_are_not_the_total(line: str):
    assert total(line) is None
    assert total(f"TOTAL 45.500\n{line}") == "45.500"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("GRAND TOTAL 45.500\nTOTAL 40.000", "45.500"),  # a specific label beats a plain TOTAL, in any order
        ("TOTAL 40.000\nTOTAL BAYAR 45.500", "45.500"),
        ("DUE 45.500\nTOTAL 40.000", "40.000"),  # a label outside Shay's list never beats one on it
        ("TOTAL 50.000\nDISC 4.500\nTOTAL 45.500", "45.500"),  # equal labels: the last one
        ("GRAND TOTAL ee,\nTOTAL 45.500", "45.500"),  # a specific label without an amount does not block
        ("999.999\nTOTAL 45.500\n888.888", "45.500"),  # neither the first nor the largest amount
    ],
)
def test_priority(text: str, expected: str):
    assert total(text) == expected


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("DUE 19,500", "19,500"),  # 389
        ("mee) DU 1,241,790", "1,241,790"),  # 266
        ("TL 49,000", "49,000"),  # 518
        ("Jml Rupiah Rp.217,685", "Rp.217,685"),  # 507
    ],
)
def test_weak_labels_from_the_development_photos(line: str, expected: str):
    assert total(line) == expected


@pytest.mark.parametrize(
    ("printed", "expected"),
    [
        ("Rp 45.500", "Rp 45.500"),
        ("45,500.00", "45,500.00"),
        ("62.000,00", "62.000,00"),
        ("1.591.600", "1.591.600"),
        ("154 000", "154 000"),
        ("45500", "45500"),
        ("45.50", "45.50"),
        ("237 ,997 =, |", "237,997"),  # 203: OCR put a space beside the separator
        ("30, 000", "30,000"),  # 76
        ("Rp. 20. 000", "Rp. 20.000"),  # 793
        ("3 100.000", "100.000"),  # a count, then the amount
        ("45.500 (incl. tax 4.500)", "45.500"),
    ],
)
def test_amount_is_returned_as_printed(printed: str, expected: str):
    assert total(f"TOTAL {printed}") == expected


@pytest.mark.parametrize("text", ["TOTAL 28, MI", "TOTAL 2 ood |", "TOTAL 10%", "TOTAL 10.00 %", "TOTAL 081234567890"])  # 385, 127
def test_text_that_is_not_an_amount(text: str):
    assert total(text) is None


def test_ocr_that_lost_the_first_letter():
    assert total("Otal...... 41,000") == "41,000"  # 273


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (": Tota Rp, 35.000 |", "35.000"),  # dev_validation/26
        ("Tota) Rp) 35000 |", "35000"),  # dev_validation/26, second pass
        ("eee OTA 72.000 $", "72.000"),  # dev_validation/79
        ("Tota 45.500 Item 3", "45.500"),
        ("Tota 45.500\nTota Item: 600", "45.500"),
        ("TOTAL 45.500\nTota 99.000", "45.500"),  # every other label comes first
        ("DUE 45.500\nTota 99.000", "45.500"),
    ],
)
def test_label_that_lost_its_last_letter(text: str, expected: str):
    assert total(text) == expected


def test_amount_on_the_next_line():
    assert total("TOTAL\n\n/, 23,000\nCASH 32.000") == "23,000"  # 520, sparse text


@pytest.mark.parametrize(
    "text",
    [
        "GRAND TOTAL\nCASH [54,000]",  # 464: the next line has its own label
        "ITEM QTY PRICE TOTAL\nKopi Susu 1 18.000",  # a table heading
        "TOTAL\nx\n23.000",  # only the immediately following line
        "Total Item:\n25.000",
    ],
)
def test_amount_is_not_taken_from_an_unrelated_line(text: str):
    assert total(text) is None


@pytest.mark.parametrize(
    ("printed", "ambiguous"),
    [
        ("25/12/2025", False),
        ("12/25/2025", False),
        ("2025-12-25", False),
        ("2025-03-04", False),
        ("25-12-2025", False),
        ("25.12.2025", False),
        ("25/12/25", False),
        ("03/04/2025", True),
        ("03-04-25", True),
        ("04/04/2025", False),  # the same date in both orders
        ("25 Dec 2025", False),
        ("25-Des-2025", False),
        ("3 Agustus 2025", False),
        ("December 25, 2025", False),
        ("25MAY2025", False),
    ],
)
def test_date_formats(printed: str, ambiguous: bool):
    match = find_date(f"Toko Kopi\n{printed} 14:05\nTOTAL 45.500")
    assert match and (match.text, match.ambiguous) == (printed, ambiguous)


@pytest.mark.parametrize("label", ["DATE", "Receipt Date:", "INVOICE DATE", "Tanggal", "Tgl."])
def test_date_near_a_label_is_preferred(label: str):
    for text in (f"01/02/2020\n{label} 25/12/2025", f"01/02/2020\n{label}\n25/12/2025"):
        match = find_date(text)
        assert match and match.text == "25/12/2025"


@pytest.mark.parametrize(
    "text",
    [
        "14:05:33",
        "14.05.33",
        "Telp 021-55-1234",
        "0812-3456-7890",
        "INV-12-05-2023",
        "INV12-05-2023-77",
        "No. 2025-13-45",
        "32/12/2025",
        "13/13/2025",
        "12/05/1023",
        "TOTAL 1.234.567",
        "",
    ],
)
def test_text_that_is_not_a_date(text: str):
    assert find_date(text) is None
