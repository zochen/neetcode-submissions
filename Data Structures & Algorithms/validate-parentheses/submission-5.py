class Solution:
    '''same solution, using dictionary'''
    def isValid(self, s: str) -> bool:
        stack = []
        validParentheses = {'}':'{', ']':'[', ')':'('}

        for c in s:
            if c in validParentheses:
                if stack and validParentheses[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False
