class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower_text = s.lower()
        left = 0
        right = len(lower_text) - 1
        

        while (left < right):
            while left < right and not lower_text[left].isalnum():
                left += 1
            while left < right and not lower_text[right].isalnum():
                right -= 1
            if lower_text[left] != lower_text[right]:
                return False
            left += 1
            right -= 1
        return True