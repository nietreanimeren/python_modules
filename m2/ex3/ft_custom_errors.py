class GardenError(Exception):
    def __init__(self, message="Unknown Garden Error") -> None:
        self.message = message


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error") -> None:
        super().__init__(message)
        self.message = message


class WaterError(GardenError):
    def __init__(self, message="Unknown water error") -> None:
        super().__init__(message)
        self.message = message


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    is_wilting = True
    if is_wilting:
        try:
            print("Testing PlantError...")
            raise PlantError("The tomato is wilting!")
        except PlantError as e:
            print(f"Caught PlantError: {e}")
    print()
    water_content = 0
    if water_content < 50:
        try:
            print("Testing WaterError...")
            raise WaterError("Not enough water in the tank!")
        except WaterError as e:
            print(f"Caught WaterError: {e}")
    print()
    print("Testing catching all garden errors...")
    if is_wilting:
        try:
            raise GardenError("The tomato is wilting!")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
    if water_content < 50:
        try:
            raise GardenError("Not enough water in the tank!")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
