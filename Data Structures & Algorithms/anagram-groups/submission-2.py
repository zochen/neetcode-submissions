class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''create a hashmap whos keys are an array with 26 slots each for each character of the alphabet, value is an array, anagrams are put into the same array with the same keys.'''
        anagram_map = {}

        for str in strs:
            count = [0] * 26

            for char in str:
                count[ord(char) - ord('a')] += 1
            
            key = tuple(count)

            if key not in anagram_map:
                anagram_map[key] = []
            
            anagram_map[key].append(str)

        return list(anagram_map.values())
