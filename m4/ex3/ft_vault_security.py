def secure_archive(f: str, a: int | None,
                   c: str | None) -> tuple[bool, str]:
    try:
        if a == 1:
            with open(f, "r") as file:
                read_file = file.read()
                return (True, read_file)
        if a == 2:
            with open(f, "r") as file:
                with open("new_file.txt", "w") as new:
                    new.write(c if c else file.read())
                    return (True, "Content successfully written to new file")
        return (False, "Invalid action")
    except Exception as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", 1, None))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("foo", 1, None))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive("open.txt", 1, None))
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("open.txt", 2, None))
    print()


if __name__ == "__main__":
    main()
