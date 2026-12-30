class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])

        #check rows
        for r in range(rows):
            seen = set()

            for c in range(cols):
                num = board[r][c]

                if num == ".":
                    continue

                if num in seen:
                    return False
            
                seen.add(num)
        
        #check columns
        for c in range(cols):
            seen = set()

            for r in range(rows):
                num = board[r][c]

                if num == ".":
                    continue

                if num in seen:
                    return False
            
                seen.add(num)
        
        #check 3x3
        for box_row in range(0,9,3):
            for box_col in range(0,9,3):
                seen = set()

                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        num = board[r][c]
                        
                        if num == ".":
                            continue 
                        if num in seen:
                            return False
                        
                        seen.add(num)
    
        return True
        

            

                
  
        
                

