# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #binary search trees: values in the left subtree are smaller than the current node, and values in the right subtree are larger than the current node. 
        #preorder traversal: root -> left -> right
        #inorder traversal: left -> root -> right
        #postorder traversal: left -> right -> root
        
        #this one is inorder traversal

        values = []

        def inorder(node):
            if not node:
                return 
            
            inorder(node.left)

            values.append(node.val)

            inorder(node.right)

        inorder(root)
        return values[k-1]





