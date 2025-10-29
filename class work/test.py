



def sum_two(a, b):
    """Function that takes two parameters and returns their sum."""
    return a + b


def sum_combinations(p1, p2, p3):
    """Function that takes three parameters and calls sum_two for each unique combination."""
    # List of unique combinations
    combinations = [
        (p1, p2),
        (p1, p3),
        (p2, p3)
    ]

    total_sum = 0

    for comb in combinations:

        total_sum += sum_two(*comb)

    return total_sum

# Example usage
result = sum_combinations(4, 6, 7)
print("Total sum of all combinations:", result)
