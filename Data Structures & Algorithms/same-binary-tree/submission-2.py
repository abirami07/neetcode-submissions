# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

    #base case

        if not p and not q: #we can't say if (p and q) == None because it'll check to only see if one of them are, and not for both since we are comparing p and q together. 
            return True

        if not p or not q:
            return False 
        
        if p.val != q.val:
            return False
    
    #compare values

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

        
            
