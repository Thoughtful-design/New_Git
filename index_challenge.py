matrix = [
    [1, 2, 3],
    [4, 5, 6]
]
new=[]
for num in range(len(matrix)):
    for val in range(len(matrix[num])):
        matrix[num][val]*=10
      
print()
for num in matrix:
    print(num)
