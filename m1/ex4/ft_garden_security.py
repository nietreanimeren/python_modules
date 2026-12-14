class Plant:
    def __init__(self, name, years, height, ar, gr):
        self.name = name
        self.age = years
        self.height = height
        self.age_rate = ar
        self.growth_rate = gr

    def get_age(self) -> None:
        return self.age

    def get_height(self) -> None:
        return self.height

    def set_age(self, age) -> None:
        if age > 0:
            self.age = age
            print(f"Age updated: {self.age} days")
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


def main() -> None:
    plant = Plant("Rose", 5.0, 15.0, 30.0, 20.0)

    plant.set_age(25)
    plant.set_height(30)

    plant.set_age(-1)
    plant.set_height(-1)


if __name__ == "__main__":
    main()
