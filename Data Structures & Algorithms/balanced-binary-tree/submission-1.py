class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def depth(root):
            if root is None:
                return True, 0

            left = depth(root.left)
            right = depth(root.right)

            if not left[0] or not right[0]:
                return False, 0

            if abs(left[1] - right[1]) > 1:
                return False, 0

            return True, 1 + max(left[1], right[1])

        return depth(root)[0]