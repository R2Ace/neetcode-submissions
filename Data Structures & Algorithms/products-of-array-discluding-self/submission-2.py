class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output_arr = [1] * len(nums)

        prefix = 1

        for i in range(len(nums)):
            output_arr[i] = prefix
            prefix *= nums[i]

        suffix = 1

        for i in range(len(nums) - 1, -1, -1):
            output_arr[i] *= suffix
            suffix *= nums[i]

        return output_arr



        