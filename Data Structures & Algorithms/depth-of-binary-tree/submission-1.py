class Solution:
    def maxDepth(self, root):
        if root is None:
            print("Reached None -> return 0")
            return 0

        print(f"\nEntering node: {root.val}")

        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        d = 1 + max(left, right)

        print(f"Node: {root.val} | Left: {left} | Right: {right} | Returning: {d}")

        return d