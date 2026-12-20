class Plant:
    def __init__(self, name, years, height, ar, gr):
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
            print(f"Age updated: {self.get_age()} days")
        else:
            print("Error, age can't be negative")
            print("Age update rejected")

    def set_height(self, height) -> None:
        if height > 0:
            self._height = height
            print(f"Height updated: {self.get_height()}cm")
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
