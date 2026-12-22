from . import light_spellbook


def validate_ingredients(ingredients: str) -> dict[str, str]:
    valid = light_spellbook.light_spell_allowed_ingredients()
    for ingredient in valid:
        if ingredient in ingredients.lower():
            return {ingredients: "VALID"}
    return {ingredients: "INVALID"}
