def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    match unit:
        case "packets":
            print(f"{seed_type} seeds: {quantity} packets available")
        case "grams":
            print(f"{seed_type} seeds: {quantity} grams total")
        case "area":
            print(f"{seed_type} seeds: {quantity} square meters")
        case _:
            print("Unknown unit type")
