import pytest

from praktikum.bun import Bun

def test_bun_unit():
    bun = Bun("Black bun", 100)

    assert bun.name == "Black bun"
    assert bun.price == 100

@pytest.mark.parametrize(
    "name, expected_name",
    [
        ("Black bun", "Black bun"),
        ("Write bun", "Write bun"), 
        ("Red bun", "Red bun"),
    ]
)
def test_get_name(name, expected_name):
    bun = Bun(name, 100)

    assert bun.get_name() == expected_name

@pytest.mark.parametrize(
    "price, expected_price",
    [
        (100, 100),
        (200, 200),
        (350.5, 350.5),
    ]
)
def test_get_price(price, expected_price):
    bun = Bun("Black bun", price)

    assert bun.get_price() == expected_price