import pytest
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from unittest.mock import Mock

def test_init():
    burger=Burger()

    assert burger.bun is None
    assert burger.ingredients == []

def test_set_buns():
    burger = Burger()
    bun = object()

    burger.set_buns(bun)
    assert burger.bun == bun

def test_add_ingredient():
    burger = Burger()
    ingredient = Ingredient("SAUCE", "Hot sauce", 100)
    burger.add_ingredient(ingredient)

    assert ingredient in burger.ingredients
    assert len(burger.ingredients) == 1

def test_remove_ingredient():
    burger = Burger()
    ingredient1 = Ingredient("SAUSA", "Hot sauce", 100)
    ingredient2 = Ingredient("FILLING", "Cutlet", 200)

    burger.add_ingredient(ingredient1)
    burger.add_ingredient(ingredient2)

    burger.remove_ingredient(0)
    assert burger.ingredients == [ingredient2]

def test_move_ingredient():
    burger = Burger()

    ingredient1 = Ingredient("SAUCE", "Hot sauce", 100)
    ingredient2 = Ingredient("FILLING", "Cutlet", 200)
    ingredient3 = Ingredient("FILLING", "Tomato", 50)

    burger.add_ingredient(ingredient1)
    burger.add_ingredient(ingredient2)
    burger.add_ingredient(ingredient3)

    burger.move_ingredient(0, 2)

    assert burger.ingredients == [
        ingredient2,
        ingredient3,
        ingredient1
    ]

@pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_price" ,
        [
            (100, [50, 30], 280),
            (200, [25], 425),
            (150, [], 300),
            (250, [100, 50, 25], 675),
        ]
)
def test_get_price(bun_price, ingredient_prices, expected_price):
    burger = Burger()

    bun = Mock()
    bun.get_price.return_value = bun_price
    burger.set_buns(bun)

    for price in ingredient_prices:
        ingredient = Mock()
        ingredient.get_price.return_value = price
        burger.add_ingredient(ingredient)

    assert burger.get_price() == expected_price

def test_get_receipt():
    burger = Burger()
    bun = Mock()
    bun.get_name.return_value="Black bun"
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