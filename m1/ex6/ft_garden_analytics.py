class Plant:
    def __init__(self, name, years, height, ar, gr) -> None:
        self.name = name
        self._age = years
        self.height = height
        self.age_rate = ar
        self.growth_rate = gr
        self._stats = self.Statistics()

    def grow(self) -> None:
        self.height += self.growth_rate
        self._stats._grow_count += 1

    def age(self) -> None:
        self._age += self.age_rate
        self._stats._age_count += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self._age} days old")
        self._stats._show_count += 1

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self.height

    def set_age(self, age) -> None:
        if age > 0:
            self._age = age
            print(f"Age updated: {self._age} days")
        else:
            print("Error, age can't be negative")
            print("Age update rejected")

    def set_height(self, height) -> None:
        if height > 0:
            self.height = height
            print(f"Height updated: {self.height}cm")
        else:
            print("Error, height can't be negative")
            print("Height update rejected")

    @staticmethod
    def check_age(age) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> Plant:
        return Plant("Unknown plant", 0, 0, 0, 0)

    class Statistics:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

    def display_stats(self):
        print(f"Statistics for {self.name}")
        print(f"{self._stats._grow_count} grow, {self._stats._age_count} age,"
              f" {self._stats._show_count} show")


class Flower(Plant):
    def __init__(self, name, age, height, ar, gr, color,
                 has_bloomed=False) -> None:
        super().__init__(name, age, height, ar, gr)
        self.color = color
        self.has_bloomed = has_bloomed

    def bloom(self) -> None:
        self.has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.has_bloomed:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")


class Seed(Flower):
    def __init__(self, flower, seeds=0) -> None:
        self.flower = flower
        self.seeds = seeds

    def show(self) -> None:
        print(f"Seeds: {round(self.seeds)}")


class Tree(Plant):
    def __init__(self, name, age, height, ar, gr,
                 trunk_diameter, producing_shade) -> None:
        super().__init__(name, age, height, ar, gr)
        self.trunk_diameter = trunk_diameter
        self.producing_shade = producing_shade
        self._stats = self.Statistics()

    class Statistics(Plant.Statistics):
        def __init__(self) -> None:
            super().__init__()
            self._shade_count = 0

    _stats: "Tree.Statistics"

    def produce_shade(self) -> None:
        self.producing_shade = True
        print(f"{self.name} is now producing shade of"
              f" {self.get_height()}cm long"
              f" and {self.trunk_diameter}cm wide.")
        self._stats._shade_count += 1

    def display_stats(self):
        super().display_stats()
        print(f"{self._stats._shade_count} shade")


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than year? -> {Plant.check_age(400)}\n")
    print("=== Flower")
    rose = Flower("Rose", 10, 15.0, 1, 1, "red")
    rose.show()
    rose.display_stats()
    print("[asking the rose to grow and bloom]")
    for _ in range(7):
        rose.grow()
    rose.bloom()
    rose.show()
    rose.display_stats()
    print("\n=== Tree")
    oak = Tree("Oak", 365, 200.0, 1, 1, 5.0, False)
    oak.show()
    oak.display_stats()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    oak.display_stats()
    print("\n=== Seed")
    sunflower = Flower("Sunflower", 45, 80.0, 20, 30, "yellow")
    seed = Seed(sunflower)
    sunflower.show()
    seed.show()
    sunflower.display_stats()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.show()
    seed.show()
    sunflower.display_stats()
    print("\n=== Anonymous")
    anon = Flower.create_anonymous()
    anon.show()
    anon.display_stats()


if __name__ == "__main__":
    main()
