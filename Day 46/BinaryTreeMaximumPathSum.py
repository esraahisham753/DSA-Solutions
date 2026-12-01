# A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.

# The path sum of a path is the sum of the node's values in the path.

# Given the root of a binary tree, return the maximum path sum of any non-empty path.

# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxSum = -2000

        def postorder(node):
            nonlocal maxSum

            if not node:
                return 0
            
            leftSum = max(0, postorder(node.left))
            rightSum = max(0, postorder(node.right))
            total = node.val + leftSum + rightSum
            maxSum = max(maxSum, total)

            return node.val + max(leftSum, rightSum)
        
        postorder(root)

        return maxSum