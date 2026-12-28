class Solution:
    def isPalindrome(self, s: str) -> bool:
        # video solution 1

        newStr = ""
        for ch in s:
            if ch.isalnum():
                newStr+= ch.lower()
        return newStr == newStr[::-1]
        