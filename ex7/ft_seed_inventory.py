def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    match unit:
        case "packets":
            print(f"{seed_type.capitalize} seeds:", end="")
            print(f"{quantity} packets available")
        case "grams":
            print(f"{seed_type.capitalize} seeds: {quantity} grams total")
        case "area":
            print(f"{seed_type.capitalize} seeds:", end="")
            print(f"{quantity} square meters")
        case _:
            print("Unknown unit type")
