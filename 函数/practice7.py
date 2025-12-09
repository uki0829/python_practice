def make_sandwich(size, *ingredients):
    """Create a sandwich with specified size and ingredients."""
    print("\nMaking your sandwich:")

    try:
        size = int(size)
        if size >= 12:
            print(f"This is a footlong ({size} inch)")
        else:
            print(f"This is a small sandwich ({size} inch)")
    except ValueError:
        print("Invalid size. Please provide a number.")
        return

    if ingredients:
        print("Ingredients:")
        for ingredient in ingredients:
            print(f"- {ingredient}")
        print(f"\nYour {size}-inch sandwich with {', '.join(ingredients)} is ready!")
    else:
        print("No ingredients specified!")


# Example usage
make_sandwich(6, "cheese", "lettuce", "tomato")
make_sandwich(12, "cheese", "lettuce", "tomato", "pepper")
make_sandwich(16, "cheese")
