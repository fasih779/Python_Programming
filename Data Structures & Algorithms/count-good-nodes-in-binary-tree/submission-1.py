class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        queue = deque([(root, root.val)])
        l = 1

        while queue:
            level_size = len(queue)

            for _ in range(level_size):
                node, x = queue.popleft()

                if node.left:
                    if node.left.val >= x:
                        l += 1

                    queue.append((node.left, max(x, node.left.val)))

                if node.right:
                    if node.right.val >= x:
                        l += 1

                    queue.append((node.right, max(x, node.right.val)))

        return l