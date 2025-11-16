matrix = [
    [12, 45, 67],
    [23, 56, 89],
    [10, 5, 90],
    [78, 34, 21]
]
target=int(input("Enter your number: "))
count=0
for row in range(len(matrix)):
    for col in range(len(matrix[row])):
        if matrix[row][col] == target:
            matrix[row][col] = 150
            count+=1
print("Updated list")

for row in matrix:
    print(row)
print(f" The matrix was changed {count} times")    
nums = [2, 4, 6, 8]

for i in range(len(nums)):
    nums[i] = nums[i] ** 2

    print(nums)
