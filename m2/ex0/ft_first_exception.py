def input_temperature(temp_str) -> int:
    return int(temp_str)


def test_temperature(input) -> None:
    try:
        print(f"Input data is '{input}'")
        a = input_temperature(input)
        print(f"Temperature is now {a}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")


def main() -> None:
    print("=== Garden Temperature ===\n")
    test_temperature(25)
    print()
    test_temperature("abc")
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
