# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        sum = 0
        def dfs(node):
            nonlocal sum
            if node is None:
                return
            if node.left is not None:
                if node.left.left  is None and node.left.right is None:
                    sum+=node.left.val
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return sum
        