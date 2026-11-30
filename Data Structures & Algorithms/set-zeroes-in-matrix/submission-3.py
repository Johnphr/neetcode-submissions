class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])
        rows = [1] * n
        columns = [1] * m
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    rows[i] = 0
                    columns[j] = 0
        for l in range(n):
            r = rows[l]
            if r == 0:
                for i in range(m):
                    matrix[l][i] = 0
        for l in range(m):
            c = columns[l]
            if c == 0:
                for i in range(n):
                    matrix[i][l] = 0
         