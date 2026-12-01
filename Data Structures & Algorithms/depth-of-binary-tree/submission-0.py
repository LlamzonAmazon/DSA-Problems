# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        # Base case: leaf node/empty tree root
        if not root:
            return 0

        # Recursive case: increment depth count every time we can recurse
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))