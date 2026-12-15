import sys


def main() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) == 1:
        print("No arguments received!")
    else:
        print(f"Arguments received: {len(sys.argv) - 1}")
        total = 1
        for arg in sys.argv[1:]:
            print(f"Argument {total}: {arg}")
            total += 1
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
