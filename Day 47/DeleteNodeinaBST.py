# Given a root node reference of a BST and a key, delete the node with the given key in the BST. Return the root node reference (possibly updated) of the BST.

# Basically, the deletion can be divided into two stages:

# Search for a node to remove.
# If the node is found, delete the node.

# Definition for a binary tree node.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        def removeNode(node, key):
            # not found
            if not node:
                return node
            # found
            elif key == node.val:
                # leaf
                if not node.left and not node.right:
                    return None
                # one child
                elif not node.left and node.right:
                    return node.right
                elif not node.right and node.left:
                    return node.left
                # two children
                elif node.left and node.right:
                    # find successor
                    successor = node.right

                    while successor.left:
                        successor = successor.left
                    
                    # replace values
                    node.val = successor.val

                    #remove successor from right subtree
                    node.right = removeNode(node.right, successor.val)

                    return node
            # remove from left subtree
            elif key < node.val:
                node.left = removeNode(node.left, key)
            #remove from right subtree
            elif key > node.val:
                node.right = removeNode(node.right, key)
            
            return node
        
        root = removeNode(root, key)
        return root
        