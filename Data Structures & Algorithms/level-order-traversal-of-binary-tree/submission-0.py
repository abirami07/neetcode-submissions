# Definition for a binary tree node.
from collections import deque 
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #Breadth First Search. We need a queue in this case. FIFO, first in first out. 

        if not root:
            return []
        
        queue = deque([root]) #need to do this, to make root into a deque
        result = []

        while queue:
            level_size = len(queue)
            level = []
            for i in range(level_size):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(level)
        
        return result
            

