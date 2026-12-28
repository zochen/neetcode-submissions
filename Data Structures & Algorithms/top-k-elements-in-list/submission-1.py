class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # create a map for the frequency for each number
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        # sort this list in descending order, must use list as sort doesn't work with map
        return sorted(count.keys(), key=lambda x: count[x], reverse=True)[:k]