class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = 1
        right = 1
        multiplier_list = [0] * len(nums)

        for i, num in enumerate(nums):
            multiplier_list[i] = left
            left = left * num

        for i, num in reversed(list(enumerate(nums))):
            multiplier_list[i] *= right
            right = right * num

        return multiplier_list


        