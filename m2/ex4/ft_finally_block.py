class GardenError(Exception):
    def __init__(self, message="Unknown garden error") -> None:
        self.message = message


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message="Unknown water error") -> None:
        super().__init__(message)


def water_plant(plant_name) -> None:
    capital = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if plant_name[0] in capital:
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(plants) -> None:
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}\n.. ending tests and returning to main")
    finally:
        print("Closing watering system")


def main() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing valid plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])
    print("\nTesting valid plants...")
    test_watering_system(["Tomato", "lettuce"])
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
