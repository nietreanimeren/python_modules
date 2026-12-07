import sys


def main() -> None:
    args = sys.argv
    print("=== Cyber Archive Recovery ===")
    try:
        filename = args[1]
        print(f"Accessing file '{filename}'")
        try:
            line_count = 1
            file = open(filename, "r")
            print("---\n\n")
            for line in file:
                print(f"[FRAGMENT 00{line_count}] {line.strip("\n")}")
                line_count += 1
            print("\n\n---")
        except Exception as e:
            print(f"Error opening file '{filename}': {e}")
    except Exception:
        print("Usage: ft_ancient_text.py <file>")


if __name__ == "__main__":
    main()
