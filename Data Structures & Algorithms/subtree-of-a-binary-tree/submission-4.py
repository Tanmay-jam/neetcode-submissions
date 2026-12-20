# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

def isSame(p, q):
    if not p and not q:
        return True
    if not p or not q:
        return False
    return isSame(p.left, q.left) and isSame(p.right, q.right) and p.val==q.val

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        ans = False
        if not root:
            return False
        if root.val==subRoot.val:
            ans =  isSame(root, subRoot)
        return ans or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)