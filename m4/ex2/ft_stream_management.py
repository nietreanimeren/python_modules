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
            file = open(filename)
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
            sys.stdout.write("\nEnter new file name (or empty): ")
            sys.stdout.flush()
            new_file_name = sys.stdin.readline().strip()
            if not new_file_name:
                print("Not saving data.")
            else:
                try:
                    f = open(new_file_name, "w")
                    sys.stdout.write(f"Saving data to '{new_file_name}'\n")
                    sys.stdout.flush()
                    for line in lines:
                        data = "".join([line.strip("\n"), "#"])
                        f.write(f"{pf}{lc:03}] {data}\n")
                        lc += 1
                    sys.stdout.write(f"Data saved in file "
                                     f"'{new_file_name}'.\n")
                    sys.stdout.flush()
                    f.close()
                except Exception as e:
                    sys.stdout.flush()
                    sys.stderr.write(f"[STDERR] Error opening file "
                                     f"'{new_file_name}': {e}\n")
        except Exception as e:
            sys.stdout.flush()
            sys.stderr.write(f"[STDERR] Error opening file "
                             f"'{filename}': {e}\n")
    except Exception:
        sys.stdout.flush()
        sys.stderr.write("[STDERR] Usage: ft_stream_management.py <file>\n")


if __name__ == "__main__":
    main()
