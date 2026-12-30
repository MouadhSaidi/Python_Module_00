def ft_count_harvest_recursive():
    num: int = int(input("Days until harvest: "))
    print_days(num)
    print("Harvest time!")


def print_days(n: int):
    if n <= 0:
        return
    print_days(n - 1)
    print(f"Day {n}")
