import random
from typing import Generator

names = [
    "Aiden",
    "Rivers",
    "Solstice",
    "Matt",
    "Kyle",
    "Richie",
    "Ryan",
    "Drew"
]
actions = [
    "Walk",
    "Sleep",
    "Drop Dead",
    "Chase",
    "Attack",
    "Play",
    "Bore",
    "Come"
]


def gen_event() -> Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(names), random.choice(actions))


def consume_event(streams) -> Generator:
    while streams:
        element = random.choice(streams)
        print(f"Got event from list: {element}")
        streams.remove(element)
        yield element


def main() -> None:
    print("=== Game Data Stream Processor ===")
    stream = gen_event()
    streams = []
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} did action {action}")
    for _ in range(10):
        streams.append(next(stream))
    print(f"Built list of 10 events: {streams}")
    for stream in consume_event(streams):
        print(f"Remains in list: {streams}")


if __name__ == "__main__":
    main()
