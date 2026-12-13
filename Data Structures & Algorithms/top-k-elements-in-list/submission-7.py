class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}

        for n in nums:
            counter[n] = 1 + counter.get(n, 0)
        
        tuples = [(v, k) for k, v in counter.items()]
        tuples.sort(reverse=True)

        res = []

        for i in range(k):
            res.append(tuples[i][1])
        
        return res