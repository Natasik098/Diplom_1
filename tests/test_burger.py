import pytest
from unittest.mock import Mock

from praktikum.burger import Burger

class TestBurger:

    def test_set_buns(self):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = 100

        burger.set_buns(bun)

        assert burger.get_price() == 200

    def test_add_ingredient(self):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        ingredient = Mock()
        ingredient.get_price.return_value = 50
        burger.add_ingredient(ingredient)

        assert burger.get_price() == 250

    def test_remove_ingredient(self):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        ingredient1 = Mock()
        ingredient1.get_price.return_value = 100

        ingredient2 = Mock()
        ingredient2.get_price.return_value = 200

        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)

        burger.remove_ingredient(0)

        assert burger.get_price() == 400

    def test_move_ingredient(self):
        burger = Burger()

        bun = Mock()
        bun.get_name.return_value = "Black bun"
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        ingredient1 = Mock()
        ingredient1.get_type.return_value = "SAUCE"
        ingredient1.get_name.return_value = "Hot sauce"
        ingredient1.get_price.return_value = 100

        ingredient2 = Mock()
        ingredient2.get_type.return_value = "FILLING"
        ingredient2.get_name.return_value = "Cutlet"
        ingredient2.get_price.return_value = 200

        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)

        burger.move_ingredient(0, 1)

        receipt = burger.get_receipt()

        assert receipt.index("filling Cutlet") < receipt.index("sauce Hot sauce")

    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_price",
        [
            (100, [50, 30], 280),
            (200, [25], 425),
            (150, [], 300),
            (250, [100, 50, 25], 675),
        ]
    )
    def test_get_price(self, bun_price, ingredient_prices, expected_price):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)

        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    def test_get_receipt(self):
        burger = Burger()

        bun = Mock()
        bun.get_name.return_value = "Black bun"
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        ingredient = Mock()
        ingredient.get_type.return_value = "SAUCE"
        ingredient.get_name.return_value = "Hot sauce"
        ingredient.get_price.return_value = 50

        burger.add_ingredient(ingredient)

        expected_receipt = (
            "(==== Black bun ====)\n"
            "= sauce Hot sauce =\n"
            "(==== Black bun ====)\n"
            "\n"
            "Price: 250"
        )

        assert burger.get_receipt() == expected_receipt