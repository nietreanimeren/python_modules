import sys
import os
import site


def check_venv() -> bool:
    return sys.prefix != sys.base_prefix


def print_information() -> None:
    venv = os.path.basename(sys.prefix) if check_venv() else "None Detected"
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {venv}")
    if check_venv():
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.")
        print("\nReagent installation path:")
        print(site.getsitepackages()[0])
    else:
        print("\nWARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print("\nTo seal the laboratory, run:")
        print("python -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows")
        print("\nThen run this program again.")


def main() -> None:
    if check_venv() is False:
        print("LABORATORY STATUS: You are working in the open\n")
    else:
        print("LABORATORY STATUS: The laboratory is sealed\n")
    print_information()


if __name__ == "__main__":
    main()

