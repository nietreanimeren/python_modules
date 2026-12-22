def main():
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    from alchemy.grimoire.dark_spellbook import dark_spell_record
    print(dark_spell_record("Despair", "Anger, sadness and arsenic"))


if __name__ == "__main__":
    main()
