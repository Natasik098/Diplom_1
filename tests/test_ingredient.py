import pytest

from praktikum.ingredient import Ingredient

class TestIngredient:

    def test_ingredient_init(self):
        ingredient = Ingredient("SAUCE", "Hot sauce", 100)

        assert ingredient.type == "SAUCE"
        assert ingredient.name == "Hot sauce"
        assert ingredient.price == 100

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            ("SAUCE", "Hot sauce", 100),
            ("FILLING", "Cutlet", 150),
            ("SAUCE", "BBQ sauce", 50),
        ]
    )
    def test_get_type(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)

        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            ("SAUCE", "Hot sauce", 100),
            ("FILLING", "Cutlet", 150),
            ("FILLING", "Cheese", 80),
        ]
    )
    def test_get_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)

        assert ingredient.get_name() == name

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            ("SAUCE", "Hot sauce", 100),
            ("FILLING", "Cutlet", 150),
            ("SAUCE", "BBQ sauce", 50),
        ]
    )
    def test_get_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)

        assert ingredient.get_price() == price