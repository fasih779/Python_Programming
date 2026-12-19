# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(root,min_val,max_val):
            if root is None:
                return True
            if root.val<=min_val or root.val>=max_val:
                return False
            left=valid(root.left,min_val,root.val)
            right=valid(root.right,root.val,max_val)
            return left and right
        depth=valid(root,float("-inf"),float("inf"))  
        return depth             
                    
        