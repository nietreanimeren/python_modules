import sys


E = f"No Scores Provided. Usage: python3 {sys.argv[0]} <score1> <score2> ..."


def main() -> None:
    print("=== Player Score Analytics ===")
    args = sys.argv[1:]
    if len(args) == 0:
        raise ValueError(E)

    parsed_args = []
    for arg in args:
        try:
            parsed_args.append(int(arg))
        except ValueError:
            print(f"Invalid parameter: {arg}")
    if len(parsed_args) > 0:
        print(f"Scores Processed: {parsed_args}")
        print(f"Total Players: {len(parsed_args)}")
        print(f"Total Score: {sum(parsed_args)}")
        print(f"High Score: {max(parsed_args)}")
        print(f"Low Score: {min(parsed_args)}")
        print(f"Score Range: {max(parsed_args) - min(parsed_args)}")
    else:
        raise ValueError(E)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(e)
