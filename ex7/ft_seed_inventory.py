def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    name: str = seed_type.capitalize()
    match unit:
        case "packets":
            print(f"{name} seeds: {quantity} packets available")
        case "grams":
            print(f"{name} seeds: {quantity} grams total")
        case "area":
            print(f"{name} seeds: covers {quantity} square meters")
        case _:
            print("Unknown unit type")
