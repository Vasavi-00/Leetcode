# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        inorder_map = {}
        for i in range(len(inorder)):
            inorder_map[inorder[i]] = i
        postorder_index = len(postorder)-1
        def dfs(left,right):
            nonlocal postorder_index
            if left>right:
                return None
            root_value = postorder[postorder_index]
            postorder_index-=1
            root = TreeNode(root_value)
            mid = inorder_map[root_value]
            root.right = dfs(mid+1,right)
            root.left = dfs(left,mid-1)
            return root
        return dfs(0,len(inorder)-1)
