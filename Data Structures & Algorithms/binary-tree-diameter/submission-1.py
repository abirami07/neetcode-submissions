# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        #diameter of a binary tree is the max among hte sums of the left height and right height of the nodes in the tree.

        
        diameter = 0

        def dfs(node):
            nonlocal diameter
            
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            #return the longest diameter found
            diameter = max(diameter, left + right)

            return 1 + max(left,right) #--> tells the parent node how tall the subtree is 
        
        dfs(root)
        return diameter
        

    """ 
               node = queue([root])

       if not root:
            return 0 

        if node.left:
            diameter += 1
        if node.right:
            diameter += 1
        
        d = root.left + root.right
        max(len(root.left, root.right))
    """
