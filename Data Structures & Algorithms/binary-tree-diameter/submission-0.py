# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ans = 0

        def calculate(root):
            nonlocal ans
            if not root:
                return 0

            left = calculate(root.left)
            right = calculate(root.right)

            ans = max(ans, left+right)
            return 1 + max(left, right)

        calculate(root)
        return ans