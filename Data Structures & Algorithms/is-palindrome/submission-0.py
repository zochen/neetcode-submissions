class Solution:
    def isPalindrome(self, s: str) -> bool:
        # have a pointer i, j at both sides of the string
        # actually instead of i, j use indexing, index up to half
        # evaluate if it is the same by ascii value (if it is within capital letters, convert to lower case)
        i = 0
        j = len(s) - 1
        while i < j:
            while i < j and not ((ord(s[i]) >= ord('A') and ord(s[i]) <= ord('Z')) or (ord(s[i]) >= ord('a') and ord(s[i]) <= ord('z')) or (ord(s[i]) >= ord('0') and ord(s[i]) <= ord('9'))):
                i += 1
            while i < j and not ((ord(s[j]) >= ord('A') and ord(s[j]) <= ord('Z')) or (ord(s[j]) >= ord('a') and ord(s[j]) <= ord('z')) or (ord(s[j]) >= ord('0') and ord(s[j]) <= ord('9'))):
                j -= 1

            a = ord(s[i])
            b = ord(s[j])
            if a >= ord('A') and a <= ord('Z'):
                a = a - ord('A') + ord('a')
            if b >= ord('A') and b <= ord('Z'):
                b = b - ord('A') + ord('a')
            if a != b:
                print(s[i], s[j])
                return False
            i += 1
            j -=1
        return True

