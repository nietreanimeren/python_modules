import sys

inventory: dict[str | None, int] = {}


def parse_args() -> None:
    args = sys.argv[1:]
    try:
        for arg in args:
            item, quantity = arg.split(":")
            try:
                if item in inventory:
                    print(f"Redundant item '{item}' - discarding")
                    continue
                inventory[item] = int(quantity)
            except ValueError:
                print(f"Quantity error for '{item}': invalid" +
                      "literal for int() with base 10: '{quantity}'")
    except ValueError:
        print(f"Error - invalid parameter '{arg}'")
    print(f"Got inventory: {inventory}")


def main() -> None:
    print("=== Inventory System Analysis ===")
    parse_args()
    items = []
    values = []
    for key in inventory.keys():
        items.append(key)
    for val in inventory.values():
        values.append(val)
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(inventory)} items: {sum(values)}")
    for item, qnt in inventory.items():
        print(f"Item {item} represents {round((sum(values)/100)*qnt, 1)}%")
    most = None
    least = None
    for item, quantity in inventory.items():
        if most is None or quantity > inventory[most]:
            most = item
        if least is None or quantity < inventory[least]:
            least = item
    if len(inventory.items()) != 0:
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
