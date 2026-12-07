def garden_operations(operation_number) -> None:
    print(f"Testing operation {operation_number}...")
    if operation_number == 0:
        try:
            a = int("abc")
            print(a)
        except ValueError as e:
            print(f"Caught ValueError: {e}")
    if operation_number == 1:
        try:
            a = 20 / 0
            print(a)
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
    if operation_number == 2:
        try:
            open("hello.txt")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
    if operation_number == 3:
        try:
            a = "hello" + 123
            print(a)
        except TypeError as e:
            print(f"Caught TypeError: {e}")
    if 0 > operation_number or 4 <= operation_number:
        print("Operation completed successfully")
    return


def test_error_types() -> None:
    garden_operations(0)
    garden_operations(1)
    garden_operations(2)
    garden_operations(3)
    garden_operations(4)


def main():
    print("=== Garden Error Types Demo ===")
    test_error_types()


if __name__ == "__main__":
    main()
