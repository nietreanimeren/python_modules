import random


achievement_list = {
    "Tachyon",
    "Feline, the White",
    "Cryogenic",
    "Godlike",
    "The Warden",
    "The Invigilator",
    "Ghoul",
    "The Cursed",
    "The Flash",
    "Do you know the definition of insanity?",
    "Why are the walls moving?",
    "EVA Pilot",
    "Supreme",
    "Wind God Girl",
    "The Absorbed"
}


def gen_player_achievements() -> set[str]:
    rand = random.randint(0, len(achievement_list))
    return set(random.sample(list(achievement_list), rand))


def main() -> None:
    print("=== Achievement Tracker System ===")
    aa = gen_player_achievements()
    ba = gen_player_achievements()
    ca = gen_player_achievements()
    da = gen_player_achievements()
    print(f"Player Alice: {aa}")
    print(f"Player Bob: {ba}")
    print(f"Player Charlie: {ca}")
    print(f"Player Dylan: {da}\n")
    print(f"All distinct achievements: {achievement_list}\n")
    common = aa & ba & ca & da
    print(f"Common achievements: {common}\n")
    print(f"Only Alice has: {aa.difference(ba, ca, da)}")
    print(f"Only Bob has: {ba.difference(aa, ca, da)}")
    print(f"Only Charlie has: {ca.difference(aa, ba, da)}")
    print(f"Only Dylan has: {da.difference(aa, ba, ca)}\n")
    print(f"Alice is missing: {aa ^ achievement_list}")
    print(f"Bob is missing: {ba ^ achievement_list}")
    print(f"Charlie is missing: {ca ^ achievement_list}")
    print(f"Dylan is missing: {da ^ achievement_list}")


if __name__ == "__main__":
    main()
