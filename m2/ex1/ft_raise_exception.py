def input_temperature(temp_str) -> int:
    if 0 <= int(temp_str) <= 40:
        return int(temp_str)
    if int(temp_str) > 40:
        raise ValueError(f"{temp_str}°C is too hot for plants (max 40°C)")
    if int(temp_str) < 0:
        raise ValueError(f"{temp_str}°C is too cold for plants (min 0°C)")


def test_temperature(input) -> None:
    try:
        print(f"Input data is '{input}'")
        a = input_temperature(input)
        print(f"Temperature is now {a}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")


def main():
    print("=== Garden Temperature Checker ===\n")
    test_temperature(25)
    print()
    test_temperature("abc")
    print()
    test_temperature(100)
    print()
    test_temperature(-50)
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
