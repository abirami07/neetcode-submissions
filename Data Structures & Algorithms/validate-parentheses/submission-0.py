class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matches = {')':'(', '}':'{', ']':'['}

        for char in s:
            if char in "([{":
                stack.append(char)
            else: 
                if not stack or stack[-1] != matches[char]: #not stack means stack is empty, stakc[-1] is the last element
                    return False
                stack.pop()

        
        return not stack

        

        