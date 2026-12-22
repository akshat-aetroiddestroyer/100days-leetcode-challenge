class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        def dfs(node, minimum, maximum):

            if not node:
                return True

            if node.val <= minimum or node.val >= maximum:
                return False

            return (
                dfs(node.left, minimum, node.val)
                and dfs(node.right, node.val, maximum)
            )

        return dfs(root, float('-inf'), float('inf'))