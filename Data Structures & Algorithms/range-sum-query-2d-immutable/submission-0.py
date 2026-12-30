class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows, cols = len(matrix), len(matrix[0])
        prefix_sum = [[0] * cols for _ in range(rows)]

        prefix_sum[0][0] = matrix[0][0]
        for row in range(1, rows):
            prefix_sum[row][0] = prefix_sum[row-1][0] + matrix[row][0]
        for col in range(1, cols):
            prefix_sum[0][col] = prefix_sum[0][col-1] + matrix[0][col]
        
        for row in range(1, rows):
            for col in range(1, cols):
                prefix_sum[row][col] = prefix_sum[row-1][col] + prefix_sum[row][col-1] - prefix_sum[row-1][col-1] + matrix[row][col]
        
        self.prefix_sum = prefix_sum

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.prefix_sum
        total = p[row2][col2]
        if row1 > 0:
            total -= p[row1-1][col2]
        if col1 > 0:
            total -= p[row2][col1-1]
        if row1 > 0 and col1 > 0:
            total += p[row1-1][col1-1]
        return total


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)