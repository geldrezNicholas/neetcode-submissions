class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left1, right1 = 0, len(matrix) - 1

        while left1 <= right1:
            mid1 = (left1 + right1)//2

            if target < matrix[mid1][0]:
                right1 = mid1 - 1
            elif target > matrix[mid1][-1]:
                left1 = mid1 + 1
            else:
                left2, right2 = 0, len(matrix[mid1]) - 1

                while left2 <= right2:
                    mid2 = (left2 + right2)//2
                    if target < matrix[mid1][mid2]:
                        right2 = mid2 - 1
                    elif target > matrix[mid1][mid2]:
                        left2 = mid2 + 1
                    else:
                        return True
                return False
        return False