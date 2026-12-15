import random

initial = [
    "Alice",
    "bob",
    "Rivers",
    "charlie",
    "Keagan",
    "Amy",
    "red",
    "kevin"
]


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {initial}")
    cl = [name.capitalize() for name in initial]
    co = [name for name in initial if 'A' <= name[0] <= 'Z']
    print(f"New list with all names capitalized: {cl}")
    print(f"New list of capitalized names only: {co}\n")
    sd = {name: random.randint(0, 1000) for name in cl}
    print(f"Score dict: {sd}")
    avg = sum(sd.values())/len(sd)
    print(f"Score average is {avg}")
    nd = {name: score for name, score in sd.items() if score > avg}
    print(f"High scores: {nd}")


if __name__ == "__main__":
    main()
