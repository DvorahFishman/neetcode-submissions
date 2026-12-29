class Solution:
    def isPalindrome(self, s: str) -> bool:
        forward = (c.lower() for c in s if c.isalnum())
        backward = (c.lower() for c in reversed(s) if c.isalnum())
        return all(a == b for a, b in zip(forward, backward))