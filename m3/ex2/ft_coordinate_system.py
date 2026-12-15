import math


def read_coords() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            coords = tuple(float(n) for n in raw.split(','))
            if len(coords) != 3:
                raise ValueError
            return coords
        except ValueError:
            print("Invalid syntax")


def get_player_pos() -> None:
    print("Get a first set of coordinates")
    c1 = read_coords()
    print(f"Got a first tuple: {c1}")
    print(f"it includes: X={c1[0]}, Y={c1[1]}, Z={c1[2]}")
    distance = math.sqrt(c1[0]**2 + c1[1]**2 + c1[2]**2)
    print(f"Distance to center: {round(distance, 4)}")

    print("Get a second set of coordinates")
    c2 = read_coords()
    print(f"Got a second tuple: {c2}")
    print(f"it includes: X={c2[0]}, Y={c2[1]}, Z={c2[2]}")
    distance = math.sqrt((c2[0] - c1[0])**2 + (c2[1] - c1[1])**2
                         + (c2[2] - c1[2])**2)
    print(f"Distance between the 2 sets of coordinates: {round(distance, 4)}")


def main():
    print("=== Game Coordinate System ===")
    get_player_pos()


if __name__ == "__main__":
    main()
