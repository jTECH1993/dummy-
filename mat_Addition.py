def matrix_addition(A, B):
    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        result.append(row)

    return result


A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

C = matrix_addition(A, B)

print("Matrix Addition:")
for row in C:
    print(row)