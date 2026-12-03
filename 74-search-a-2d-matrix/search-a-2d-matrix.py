class Solution(object):
    def searchMatrix(self, matrix, target):

        len1 = len(matrix)
        len2 = len(matrix[0])

        low = 0
        high = len1*len2 - 1

        while low <= high:
            mid = (low + high) // 2

            row = mid // len2
            col = mid % len2

            if matrix[row][col] == target:
                return True

            elif matrix[row][col] > target:
                high = mid - 1

            else:
                low = mid + 1

        return False
