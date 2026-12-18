class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_exist = {}
        for i, num in enumerate(nums):
            if target - num in num_exist:
                return [num_exist.get(target - num), i]
            num_exist[num] = i