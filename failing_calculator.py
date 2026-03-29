def average_ratios(numbers):
    total = 0
    for i in range(len(numbers)):
        # BUG: Crashes on zero
        if numbers[i] != 0:
            total += 100 / numbers[i]
        else:
            print("Warning: Division by zero encountered. Skipping this value.")
    return total / len(numbers)

print(average_ratios([10, 5, 0]))