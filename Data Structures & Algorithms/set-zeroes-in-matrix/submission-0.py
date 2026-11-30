class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        matrixCopy = []
        for row in matrix:
            matrixCopy.append(row.copy())
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    for k in range(0, len(matrix)):
                        matrixCopy[k][j] = 0
                    for k in range(0, len(matrix[0])):
                        matrixCopy[i][k] = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                matrix[i][j] = matrixCopy[i][j]
        