class Solution:
    def isPalindrome(self, s: str) -> bool:
        text_clean = s.lower()

        true_text = ""

        for c in text_clean:
            if c.isalnum():
                true_text += c

        reverse_text = true_text[::-1]

        if true_text == reverse_text:
            return True
        return False