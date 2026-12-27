class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letterCounts = {}
        letterCountt = {}
        for char in s:
            if char in letterCounts:
                letterCounts[char] += 1
            else:
                letterCounts[char] = 1
        for char in t:
            if char in letterCountt:
                letterCountt[char] += 1
            else:
                letterCountt[char] = 1

        return letterCounts == letterCountt

