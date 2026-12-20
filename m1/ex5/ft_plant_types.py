class Plant:
    def __init__(self, name, years, height, ar, gr) -> None:
        self._name = name
        self._age = years
        self._height = height
        self._age_rate = ar
        self._growth_rate = gr

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def set_age(self, age) -> None:
        if age > 0:
            self._age = age
            # print(f"Age updated: {self._age} days")
        else:
            print("Error, age can't be negative")
            print("Age update rejected")

    def set_height(self, height) -> None:
        if height > 0:
            self._height = height
            # print(f"Height updated: {self.height}cm")
        else:
            print("Error, height can't be negative")
            print("Height update rejected")

    def age(self) -> None:
        self.set_age(self.get_age() + self._age_rate)

    def grow(self) -> None:
        self.set_height(self.get_height() + self._growth_rate)

    def show(self) -> None:
        print(f"{self._name}: {round(self.get_height(), 1)}cm, "
              f"{round(self.get_age(), 1)} days old")


class Flower(Plant):
    def __init__(self, name, years, height, ar, gr, color, has_bloomed=False):
        super().__init__(name, years, height, ar, gr)
        self._color = color
        self._has_bloomed = has_bloomed

    def bloom(self) -> None:
        self._has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if not self._has_bloomed:
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name, years, height, ar, gr,
                 trunk_diameter, producing_shade=False):
        super().__init__(name, years, height, ar, gr)
        self.trunk_diameter = trunk_diameter
        self.producing_shade = producing_shade

    def produce_shade(self) -> None:
        self.producing_shade = True
        print(f"Tree {self._name} is now producing shade of "
              f"{self.get_height()}cm"
              f" long and {self.trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name, years, height, ar, gr,
                 harvest_season, nutritional_value):
        super().__init__(name, years, height, ar, gr)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower = Flower("Rose", 10, 15.0, 1, 1, "red")
    flower.show()
    print("[asking the flower to bloom]")
    flower.bloom()
    flower.show()
    print("\n=== Tree")
    tree = Tree("Oak", 365, 200.0, 1, 1, 5.0)
    tree.show()
    print("[asking the tree to produce shade]")
    tree.produce_shade()
    print("\n=== Vegetable")
    veggie = Vegetable("Tomato", 10, 5.0, 1, 2.1, "April", 0)
    veggie.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        veggie.age()
        veggie.grow()
        veggie.nutritional_value += 1
    veggie.show()


if __name__ == "__main__":
    main()
