class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_nums = set(nums)
        current_strike = 0
        best_strike = 0
        
        for num in sorted_nums:
            if num - 1 not in sorted_nums:
                current_strike = 1
                index = 1
                while(num + index in sorted_nums):
                    current_strike += 1
                    index += 1
            if best_strike < current_strike:
                best_strike = current_strike
        return best_strike