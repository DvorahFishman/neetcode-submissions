class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for num in nums:
            freq_dict[num] = freq_dict.get(num, 0) + 1
        max_freq = []
        for i in range(k):
            cuur_max = max(freq_dict, key=freq_dict.get)
            max_freq.append(cuur_max)
            del freq_dict[cuur_max]
        return max_freq
