class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        num = 0
        op = '+'
        
        for i, char in enumerate(s):
            if char.isdigit():
                num = num * 10 + int(char)
            
            # Trigger evaluation if char is an operator or we are at the end of the string
            if char in '+-*/' or i == len(s) - 1:
                if op == '+':
                    stack.append(num)
                elif op == '-':
                    stack.append(-num)
                elif op == '*':
                    stack.append(stack.pop() * num)
                elif op == '/':
                    # int(a / b) truncates toward zero in Python (unlike a // b for negatives)
                    stack.append(int(stack.pop() / num))
                
                op = char
                num = 0
                
        return sum(stack)
