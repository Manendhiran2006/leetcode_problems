# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        r=[]
        def po(root):
            if root:
                po(root.left)
                po(root.right)
                r.append(root.val)
        po(root)
        return r           ￼Enter
