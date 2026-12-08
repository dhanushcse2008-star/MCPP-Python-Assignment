# Q2: Nested-Loop Program:
# This program prints multiplication tables from 1 to 10 in a grid.

print("MULTIPLICATION TABLES FROM 1 TO 10")
print("Each row shows the multiples of the number at the start of that row.\n")

# Outer loop selects the multiplication table (1 to 10).
for number in range(1, 11):
    # Inner loop calculates and prints multiples from 1 to 10.
    for multiplier in range(1, 11):
        print(f"{number * multiplier:4}", end="")
    print()  # Move to the next row after each table.
