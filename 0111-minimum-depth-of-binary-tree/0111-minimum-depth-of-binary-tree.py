# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        # An empty tree has a minimum depth of 0
        if not root:
            return 0

        # Start BFS from the root
        q = deque([root])
        level = 0

        while q:
            # Number of nodes at the current level
            size = len(q)
            level += 1

            # Process only the nodes belonging to this level
            for i in range(size):
                node = q.popleft()

                # The first leaf encountered gives the minimum depth
                if not node.left and not node.right:
                    return level

                # Add existing children to explore the next level
                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)