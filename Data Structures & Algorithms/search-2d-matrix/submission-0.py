class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix) - 1
        while l <= r:
            midRow = (r + l)//2
            
            if target > matrix[midRow][-1]:
                l = midRow + 1
            elif target < matrix[midRow][0]:
                r = midRow - 1
            else:
                break 
        
        if l > r: # if l > r that means the target value doesn't exist   in any of the rows
            return False

        l2 = 0
        r2 = len(matrix[midRow])
        while l2 <= r2:
            midCol = (l2 + r2)//2
            if target > matrix[midRow][midCol]:
                l2 = midCol + 1
            elif target < matrix[midRow][midCol]:
                r2 = midCol - 1
            else:
                return True
        return False
        