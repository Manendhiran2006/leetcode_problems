# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
      
        ans=[]

        def ino(root):
            if root:
                
                ans.append(root.val)
                ino(root.left)
                ino(root.right)
        ino(root)
        return ans
        ￼Enter
