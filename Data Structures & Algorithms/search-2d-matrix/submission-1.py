class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # n = len(row)
        # m = len(cols)
        # O(m * log(n))

        #  first value < target < last value

        # time complexity: O(log(m * n))
        # space complexity: O(log(n))


        def binary_search():
            return False


        top = 0
        bottom = len(matrix) - 1

        row_target = None
        while top <= bottom:
            middle = (top + bottom) // 2
            if matrix[middle][0] == target:
                return True
            elif matrix[middle][0] < target and target <= matrix[middle][len(matrix[middle])-1]:
                row_target = middle
                break
            elif target < matrix[middle][0]:
                bottom = middle - 1
            else:
                top = middle + 1
        
        if row_target is None:
            return False 
        left = 0
        right = len(matrix[row_target]) - 1
        lst = matrix[row_target]
        while left <= right:
            middle = (left + right) // 2
            if lst[middle] == target:
                return True
            elif target < lst[middle]:
                right = middle - 1
            else:
                left = middle + 1
        return False

        