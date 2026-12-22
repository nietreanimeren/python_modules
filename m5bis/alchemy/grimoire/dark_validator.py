from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> dict[str, str]:
    valid = dark_spell_allowed_ingredients()
    for ingredient in valid:
        if ingredient in ingredients.lower():
            return {ingredients: "VALID"}
    return {ingredients: "INVALID"}
