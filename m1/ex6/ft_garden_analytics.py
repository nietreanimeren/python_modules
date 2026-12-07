class Plant:
    def __init__(self, name, years, height, ar, gr):
        self.name = name
        self.age = years
        self.height = height
        self.age_rate = ar
        self.growth_rate = gr
        self._stats = self.Statictics()

    def grow(self):
        self.height += self.growth_rate
        self._stats._grow_count += 1

    def age(self):
        self.age += self.age_rate
        self._stats._age_count += 1

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")
        self._stats._show_count += 1

    def get_age(self):
        return self.age

    def get_height(self):
        return self.height

    def set_age(self, age):
        if age > 0:
            self.age = age
            print(f"Age updated: {self.age} days")
        else:
            print("Error, age can't be negative")
            print("Age update rejected")

    def set_height(self, height):
        if height > 0:
            self.height = height
            print(f"Height updated: {self.height}cm")
        else:
            print("Error, height can't be negative")
            print("Height update rejected")

    @staticmethod
    def check_age(age):
        return age > 365

    @classmethod
    def create_anonymous(cls):
        return Plant("Unknown plant", 0, 0, 0, 0)

    class Statictics:
        def __init__(self):
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def display(self):
            print(f"Stats: {self._grow_count} grow, {self._age_count} age, {self._show_count} show")


def show_statistics(plant: Plant):
    print(f"[statistics for {plant.name}]")
    print(plant._stats)

class Flower(Plant):
    def __init__(self, name, age, height, ar, gr, color):
        super().__init__(name, age, height, ar, gr)
        self.color = color

    def bloom(self):
        self.has_bloomed = True

    def show(self):
        super().show()
        print(f"Color: {self.color}")


class Seed(Flower):
    flower: Flower
    seeds: int

    def show(self):
        super().show()
        if self.flower.has_bloomed:
            print(f"{self.flower.name} is blooming beautifully!")
        else:
            print(f"{self.flower.name} has not bloomed yet")
        print(f"Seeds: {self.seeds}")


class Tree(Plant):
    def __init__(self, name, age, height, ar, gr, trunk_diameter, producing_shade, stats):
        super().__init__(name, age, height, ar, gr)
        self.trunk_diameter = trunk_diameter
        self.producing_shade = producing_shade

    class Statistics(Plant.Statictics):
        def __init__(self):
            super().__init__()
            self._shade_count = 0

    _stats = "Tree.Statistics"

    def produce_shade(self):
        self.producing_shade = True
        self._stats._shade_count += 1;
