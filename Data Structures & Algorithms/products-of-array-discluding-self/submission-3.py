class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        multiply_numbers = [1] * len(nums)
        prefix = 1
        suffix = 1
        for i in range(len(nums)):
            multiply_numbers[i] = prefix
            prefix *= nums[i]
        
        for j in range(len(nums) -1, -1, -1):
            multiply_numbers[j] *= suffix
            suffix *= nums[j]
        
        return multiply_numbers