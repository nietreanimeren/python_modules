from . import light_validator


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    validator = light_validator.validate_ingredients(ingredients)
    if validator[ingredients] == "VALID":
        return f"Spell recorded: {spell_name} ({ingredients} - VALID)"
    return (f"Unable to record spell: {spell_name}"
            f"({ingredients} - INVALID)")
