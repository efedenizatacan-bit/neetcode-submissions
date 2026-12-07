class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows = len(matrix)
        columns = len(matrix[0])

        self.prefix = []
        for i in range(rows + 1):
            row = [0] * (columns + 1)
            self.prefix.append(row)

        for r in range(1, rows + 1):
            for c in range(1, columns + 1):
                current_cell = matrix[r - 1][c - 1]
                above = self.prefix[r - 1][c]
                left = self.prefix[r][c - 1]
                above_left = self.prefix[r - 1][c - 1]
                self.prefix[r][c] = current_cell + above + left - above_left

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        above = self.prefix[row1][col2 + 1]
        left = self.prefix[row2 + 1][col1]
        above_left = self.prefix[row1][col1]
        current_cell = self.prefix[row2 + 1][col2 + 1]

        return current_cell - above - left + above_left

        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)