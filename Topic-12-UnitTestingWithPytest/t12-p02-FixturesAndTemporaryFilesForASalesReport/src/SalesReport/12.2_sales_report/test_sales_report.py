
import csv
import pytest
from sales_report import write_summary


@pytest.fixture
def sales_data():
    return [
        {"region": "South", "amount": 100},
        {"region": "North", "amount": 150},
        {"region": "North", "amount": 100},
    ]


def test_sales_summary(sales_data, tmp_path):
    output_file = tmp_path / "sales.csv"

    write_summary(sales_data, output_file)

    with open(output_file, "r", newline="") as file:
        rows = list(csv.reader(file))

    expected = [
        ["region", "total"],
        ["North", "250"],
        ["South", "100"],
    ]

    assert rows == expected


def test_empty_sales(tmp_path):
    output_file = tmp_path / "empty.csv"

    write_summary([], output_file)

    with open(output_file, "r", newline="") as file:
        rows = list(csv.reader(file))

    assert rows == [["region", "total"]]


def test_original_sales_are_not_modified(sales_data, tmp_path):
    original = [sale.copy() for sale in sales_data]
    output_file = tmp_path / "sales.csv"

    write_summary(sales_data, output_file)

    assert sales_data == original
