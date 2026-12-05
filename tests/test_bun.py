import pytest

from praktikum.bun import Bun

class TestBun:

    def test_bun_unit(self):
        bun = Bun("Black bun", 100)

        assert bun.name == "Black bun"
        assert bun.price == 100

    @pytest.mark.parametrize(
        "name, expected_name",
        [
            ("Black bun", "Black bun"),
            ("White bun", "White bun"), 
            ("Red bun", "Red bun"),
        ]
    )
    def test_get_name(self, name, expected_name):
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
    def test_get_price(self, price, expected_price):
        bun = Bun("Black bun", price)

        assert bun.get_price() == expected_price