class Plant:
    def __init__(self, name, years, height, ar, gr):
        self.name = name
        self.age = years
        self.height = height
        self.age_rate = ar
        self.growth_rate = gr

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

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


class Flower(Plant):
    color: int
    has_bloomed: bool

    def bloom(self):
        self.has_bloomed = True
    super().__init__()


class Tree(Plant):
    trunk_diameter: float
    producing_shade: bool

    def produce_shade(self):
        self.producing_shade = True


class Vegetable(Plant):
    harvest_season: bool
    nutritional_value: float
