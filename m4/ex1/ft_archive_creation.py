import sys


def main() -> None:
    args = sys.argv
    pf = "[FRAGMENT "
    print("=== Cyber Archives Recovery & Preservation ===")
    try:
        lines = []
        filename = args[1]
        print(f"Accessing file '{filename}'")
        try:
            lc = 1
            file = open(filename, "r")
            print("---\n\n")
            for line in file:
                print(f"{pf}{lc:03}] {line.strip("\n")}")
                lc += 1
                lines.append(line)
            print("\n---")
            file.close()
            print(f"File '{filename}' closed.\n")
            print("Transform Data:")
            print("---\n")
            lc = 1
            for line in lines:
                print(f"{pf}{lc:03}] {"".join([line.strip("\n"), "#"])}")
                lc += 1
            lc = 1
            new_file_name = input("\nEnter new file name (or empty): ")
            if not new_file_name:
                print("Not saving data.")
            else:
                try:
                    f = open(new_file_name, "w")
                    print(f"Saving data to '{new_file_name}'")
                    for line in lines:
                        data = "".join([line.strip("\n"), "#"])
                        f.write(f"{pf}{lc:03}] {data}\n")
                        lc += 1
                    print(f"Data saved in file '{new_file_name}'.")
                    f.close()
                except Exception as e:
                    print(f"Error opening file '{filename}': {e}")
        except Exception as e:
            print(f"Error opening file '{filename}': {e}")
    except Exception:
        print("Usage: ft_archive_creation.py <file>")


if __name__ == "__main__":
    main()
