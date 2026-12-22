import alchemy.grimoire


def main() -> None:
    print("=== Kaboom 0 ===")
    spell = "Fantasy"
    ingredients = "Earth, wind and fire"
    print("Using grimoire module directly")
    print(f"Testing record_light_spell: "
          f"{alchemy.grimoire.light_spell_record(spell, ingredients)}")


if __name__ == "__main__":
    main()
