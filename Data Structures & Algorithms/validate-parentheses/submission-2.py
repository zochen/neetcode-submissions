class Solution:
    def isValid(self, s: str) -> bool:
        cur = []

        for char in s:
            if (char == '(') or (char == '{') or (char == '['):
                cur.append(char)
            elif (char == ')'):
                if len(cur) == 0:
                    return False
                if cur.pop() != ('('):
                    return False
            elif (char == '}'):
                if len(cur) == 0:
                    return False
                if cur.pop() != ('{'):
                    return False
            elif (char == ']'):
                if len(cur) == 0:
                    return False
                if cur.pop() != ('['):
                    return False
        
        return len(cur) == 0