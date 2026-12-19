# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        result = []
        sum = 0
        def dfs(node,prod):
            nonlocal sum
            if node is None:
                return
            prod = prod*10+node.val
            if node.left is None and node.right is None:
                result.append(prod)
                sum+=prod
            else:
                dfs(node.left,prod)
                dfs(node.right,prod)
        dfs(root,0)
        return sum