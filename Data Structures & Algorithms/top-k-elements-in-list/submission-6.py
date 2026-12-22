class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)
        res = []
        for bucket in reversed(buckets[1:]):
            for num in bucket:
                res.append(num)
                if len(res) == k:
                    return res