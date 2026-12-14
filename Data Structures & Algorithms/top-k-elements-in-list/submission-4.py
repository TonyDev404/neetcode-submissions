class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_numbers = {}
        for num in nums:
            if num in count_numbers:
                count_numbers[num] += 1
            else:
                count_numbers[num] = 1

        sorted_list = sorted(count_numbers, key=count_numbers.get, reverse=True)
        return sorted_list[:k]