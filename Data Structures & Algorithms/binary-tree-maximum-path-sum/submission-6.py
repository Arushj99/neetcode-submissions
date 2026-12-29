# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.globalMax = float("-inf")
        def dfs(root, total):
            if not root:
                return 0
            
            left = dfs(root.left, total) 
            right = dfs(root.right, total)

            
            if right + root.val > left + root.val:
                total = right + root.val
            else:
                total = left + root.val
            self.globalMax = max(left + right + root.val, self.globalMax)
          
            if total < 0:
                return 0
            return total
        dfs(root, 0)
        return self.globalMax
