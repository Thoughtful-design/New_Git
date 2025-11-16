matrix = [
    [12, 45, 67],
    [23, 56, 89],
    [10, 5, 90],
    [78, 34, 21]
]

target = int(input("Enter number to replace: "))

count = 0

for row in range(len(matrix)):
    for col in range(len(matrix[row])):
        if matrix[row][col] == target:
            matrix[row][col] = 999
            count += 1

print("\nUpdated matrix:")
for row in matrix:
    print(row)

print(f"\nReplaced {count} time(s).")
