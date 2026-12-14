class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_nums = set(nums)
        best_strike = 0

        for num in sorted_nums:
            if num - 1 not in sorted_nums:
                current_strike = 1
                i = 1

                while(num + i in sorted_nums):
                    current_strike += 1
                    i += 1
                
                if best_strike < current_strike:
                    best_strike = current_strike
        return best_strike