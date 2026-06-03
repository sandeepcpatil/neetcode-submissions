class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openCloseTags = {')': '(', ']': '[', '}':'{'}
        for i in s: 
            if i in openCloseTags: 
                if stack and stack[-1] == openCloseTags[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        return True if len(stack) == 0 else False 
                