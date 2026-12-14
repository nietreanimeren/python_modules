class Plant:
    def __init__(self, name, age_var, height, gr, ar) -> None:
        self.name = name
        self.age_var = age_var
        self.height = height
        self.growth_rate = gr
        self.age_rate = ar

    name: str
    age_var: int
    height: float
    growth_rate: float
    age_rate: float

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age_var} days old")


def main() -> None:
    rose = Plant("Rose", 15, 30.0, 0.8, 1.0)
    oak = Plant("Oak", 200, 15.0, 0.5, 1.0)
    cactus = Plant("Cactus", 173, 15.5, 0.7, 1.0)
    sunflower = Plant("Sunflower", 30, 10.0, 0.4, 1.0)
    fern = Plant("Fern", 40, 20.0, 1.2, 1.0)
    plants = [rose, oak, cactus, sunflower, fern]
    print("=== Plant Factory output ===")
    for p in plants:
        print("Created: ", end="")
        p.show()


if __name__ == "__main__":
    main()
