from pydantic import BaseModel, ValidationError
from pydantic.fields import Field
from pydantic.types import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(max_length=10, min_length=3)
    name: str = Field(max_length=50, min_length=1)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: str | datetime = Field(...)
    is_operational: bool = True
    notes: str | None = Field(max_length=200)


def main() -> None:
    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="010220082345",
            is_operational=True,
            notes="cowabunga"
        )
        print("Space Station Data Validation")
        print("=============================")
        print("Valid station created: ")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print(f"Status: {station.is_operational}")
        print("=============================")
    except ValidationError as err:
        print(err)
    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=25,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="010220082345",
            is_operational=True,
            notes="cowabunga"
        )
    except ValidationError as err:
        print(err.errors()[0]["msg"])


if __name__ == "__main__":
    main()
