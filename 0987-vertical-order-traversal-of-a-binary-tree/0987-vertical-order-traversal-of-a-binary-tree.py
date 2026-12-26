# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        

        arr=[]
        
        if not root:
            return []
        q=deque([(root,0,0)])
        a=[]
        while q:
              
            node,row,column=q.popleft()
            a.append((node.val,row,column))
            if node.left:
                q.append((node.left,row+1,column-1))
            if node.right:
                q.append((node.right,row+1,column+1))

        

        lst = sorted(a, key=lambda x: (x[2], x[1], x[0]))

        d = {}

        for val, row, column in lst:
            d.setdefault(column, []).append(val)

        result = []

        for i in sorted(d):
            result.append(d[i])

        return result

