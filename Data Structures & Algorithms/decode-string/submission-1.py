class Solution:
    def decodeString(self, s: str) -> str:
        
        stack = []
        for ch in s:
            if ch == ']':
                tmp = ''
                while stack and stack[-1]!='[':
                    tmp = stack.pop() + tmp
                num = ''
                if stack[-1]=='[':stack.pop()
                while stack and stack[-1].isnumeric():
                    t = stack.pop()
                    num = t + num
                tmp = int(num)*tmp
                stack.append(tmp)
            else:
                stack.append(ch)
            print(stack)
        return ''.join(stack)
