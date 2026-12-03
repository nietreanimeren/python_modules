def ft_recursive(current, target):
    if target >= current:
        print(f"Day {current}")
        ft_recursive(current + 1, target)
    else:
        print("Harvest time!")


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    ft_recursive(1, days)
