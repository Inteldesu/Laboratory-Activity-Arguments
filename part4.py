def drink_order(drink, size="medium", iced=False):
    if not iced:
        print(f"You ordered {size} {drink}")
    else:
        print(f"you ordered {size} Iced {drink}")

drink_order("water")
drink_order("milk", "large")
drink_order("milk tea", "small", True)