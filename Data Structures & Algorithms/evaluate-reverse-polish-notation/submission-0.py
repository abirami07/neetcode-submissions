class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == "+":
                b = stack.pop() #popping removes and returns!
                a = stack.pop()
                stack.append(a + b)

            elif token == "-":
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            
            elif token == "*":
                b = stack.pop()
                a = stack.pop()
                stack.append(a*b)
            
            elif token == "/":
                b = stack.pop()
                a = stack.pop()
                stack.append(int(a/b)) #to prevent truncate division towards zero
            
            else:
                stack.append(int(token))
        
        return stack[-1]