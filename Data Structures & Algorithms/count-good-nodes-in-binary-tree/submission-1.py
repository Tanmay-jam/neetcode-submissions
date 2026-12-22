# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good_nodes=0
        def dfs(node, maxn):
            if not node:
                return
            nonlocal good_nodes
            if node.val>=maxn:
                good_nodes+=1
                maxn = max(node.val, maxn)
            dfs(node.left, maxn)
            dfs(node.right, maxn)
        dfs(root, root.val)
        return good_nodes
        
