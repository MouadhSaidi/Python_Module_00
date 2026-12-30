def ft_count_harvest_recursive() -> None:
    num: int = int(input("Days until harvest: "))
    print_days(num)
    print("Harvest time!")


def print_days(n: int) -> None:
    if n <= 0:
        return
    print_days(n - 1)
    print(f"Day {n}")
