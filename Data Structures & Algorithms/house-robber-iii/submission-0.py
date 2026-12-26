# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        
        ans = 0

        def dfs(node):
            nonlocal ans

            if not node:
                return (0, 0)

            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)

            rob_value = node.val + left_skip + right_skip
            skip_val = max(left_rob, left_skip) + max(right_rob, right_skip)


            return (rob_value, skip_val)

        root_rob, root_skip = dfs(root)
        return max(root_rob, root_skip)