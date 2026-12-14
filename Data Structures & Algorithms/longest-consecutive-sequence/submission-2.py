class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_nums = set(nums)

        best_strike = 0
        
        for num in sorted_nums:
            if num - 1 not in sorted_nums:
                current_strike = 0
                i = num
                while(i in sorted_nums):
                    current_strike += 1
                    best_strike = max(best_strike, current_strike)
                    i += 1
        return best_strike