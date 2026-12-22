import importlib


reagents = [
    "pandas",
    "numpy"
]


missing: list[str] = []


def import_reagents(name: str) -> str | None:
    try:
        reagent = importlib.import_module(name)
    except ImportError:
        return None
    return getattr(reagent, "__version__", "unknown")


def main() -> None:
    print()
    print("REAGENT STATUS: Loading reagents...")
    for reagent in reagents:
        version = import_reagents(reagent)
        if not version:
            print(f"[ERROR]: {reagent} is missing!")
            missing.append(reagent)
        else:
            if reagent == "numpy":
                print(f"[OK]: {reagent} {version} - Data manipulation ready")
            if reagent == "pandas":
                print(f"[OK]: {reagent} {version} - Numerical computation"
                      " ready")
    if len(missing) > 0:
        print("Instructions on installing the missing dependencies:")
        print()
        print("Using pip:")
        print("pip install -r ex0/requirements.txt")
        print()
        print("Using poetry:")
        print("poetry install && poetry run python ex0/loading.py")
    else:
        print("All reagents present and accounted for.")
    print("\npip vs Poetry:")
    print("")
    print("requirements.txt declares what to install: pip resolves it at "
          "install time")
    print("pyproject.toml declares the name constraints, and Poetry pins the"
          " resolved")
    print("versions in poetry.lock so every install is identical.")


if __name__ == "__main__":
    main()
