import pytest

from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

def test_database_init():
    database = Database()

    assert len(database.buns) == 3
    assert len(database.ingredients) == 6

def test_available_buns():
    database = Database()

    buns = database.available_buns()

    assert len(buns) == 3
    assert [bun.get_name() for bun in buns] == [
        "black bun",
        "white bun",
        "red bun",
    ]
    assert [bun.get_price() for bun in buns] == [100, 200, 300]

def test_available_ingredients():
    database = Database()

    ingredients = database.available_ingredients()

    assert len(ingredients) == 6

@pytest.mark.parametrize(
    "index, expected_type, expected_name, expected_price",
    [
        (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
        (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
        (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
        (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
        (5, INGREDIENT_TYPE_FILLING, "sausage", 300),
    ]
)
def test_available_ingredients_content(
    index, expected_type, expected_name, expected_price
):
    database = Database()

    ingredient = database.available_ingredients()[index]

    assert ingredient.get_type() == expected_type
    assert ingredient.get_name() == expected_name
    assert ingredient.get_price() == expected_price