class Solution:
    def isPalindrome(self, s: str) -> bool:
        temp = s.lower()
        alnum = [c for c in temp if c.isalnum()]
        return alnum == alnum[::-1]