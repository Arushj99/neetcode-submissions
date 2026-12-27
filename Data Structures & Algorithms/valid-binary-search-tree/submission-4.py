# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        self.res = True

        def valid(left, root, right):
            if not root:
                return 
            if not right < root.val < left:
                self.res = False
                return 
            valid(left, root.right, root.val)
            valid(root.val, root.left, right)
        valid(float('inf'), root, float('-inf'))
        return self.res

