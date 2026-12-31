class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}
        match = []

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        ordered = sorted(freq, key=freq.get, reverse=True)
        
        return ordered[:k]