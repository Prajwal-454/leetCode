# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findSecondMinimumValue(self, root: Optional[TreeNode]) -> int:
        if not root:
            return -1
        self.res = float('inf')
        min_val = root.val
        def dfs(node):
            if not node:
                return
            if min_val < node.val < self.res:
                self.res = node.val
            elif node.val == min_val:
                dfs(node.left)
                dfs(node.right)
        dfs(root)
        return self.res if self.res != float('inf') else -1