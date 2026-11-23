class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False
        # find row
        l_row, r_row = 0, len(matrix)-1
        mid_row = -1
        max_col = len(matrix[0]) - 1
        while l_row <= r_row:
            mid_row = (l_row + r_row) // 2
            if target >= matrix[mid_row][0] and target <= matrix[mid_row][max_col]:
                break
            elif target > matrix[mid_row][max_col]:
                l_row = mid_row + 1
            elif target < matrix[mid_row][0]:
                r_row = mid_row - 1
        l_col, r_col = 0, len(matrix[0])-1
        while l_col <= r_col:
            mid_col = (l_col + r_col) // 2
            if target == matrix[mid_row][mid_col]:
                return True
            elif target > matrix[mid_row][mid_col]:
                l_col = mid_col + 1 
            elif target < matrix[mid_row][mid_col]:
                r_col = mid_col - 1
        return False
        