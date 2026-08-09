import random

# Make random results consistent
random.seed(42)

friends = ["Ramesh", "Sunita", "Bikash", "Anjali", "Dipak"]
total_bill = 3750


def split_bill(friends, total):
    """Returns the equal amount each person pays."""
    return total / len(friends)


def pick_lucky(friends):
    """Randomly selects one lucky person."""
    return random.choice(friends)


def final_summary(friends, total):
    """Prints the final bill summary."""

    share = split_bill(friends, total)
    lucky_person = pick_lucky(friends)

    print("===================================")
    print("Thamel Restaurant Bill")
    print("===================================")

    print(f"Total Bill: NPR {total:.2f}")
    print(f"Number of Friends: {len(friends)}")
    print(f"Equal Share: NPR {share:.2f}")
    print()

    print("Each Person's Share:")
    for person in friends:
        print(f"{person}: NPR {share:.2f}")

    # Local variable for lucky person's total
    lucky_total = share + 50

    print()
    print(f"Lucky Person: {lucky_person}")
    print("Lucky Tax: NPR 50")
    print(f"{lucky_person}'s Final Total: NPR {lucky_total:.2f}")


# Call the function
final_summary(friends, total_bill)