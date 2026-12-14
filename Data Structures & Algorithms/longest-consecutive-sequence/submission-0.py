class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        consecutive_numbers = set()
        count_numbers = 1
        best_count = 1

        if not nums:
            return 0

        for num in nums:
            consecutive_numbers.add(num)
        
        sorted_set = sorted(consecutive_numbers)
        for i in range(1, len(sorted_set)):
            if sorted_set[i] - sorted_set[i - 1] == 1:
                count_numbers += 1
            else:
                count_numbers = 1
            best_count = max(best_count, count_numbers)
        return best_count
            