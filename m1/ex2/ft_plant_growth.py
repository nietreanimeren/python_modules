class Plant:
    name: str
    height: float
    age_var: int
    growth_rate: float
    age_rate: int

    def grow(self) -> None:
        self.height += self.growth_rate

    def age(self) -> None:
        self.age_var += self.age_rate


def main() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.height = 10.0
    rose.age_var = 30
    rose.growth_rate = 0.8
    rose.age_rate = 1
    for i in range(10):
        rose.grow()
        rose.age()
        print(f"{rose.name}: {round(rose.height, 1)}cm,"
              f" {rose.age_var} days old.")


if __name__ == "__main__":
    main()
