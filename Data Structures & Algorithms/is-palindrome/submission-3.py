class Solution:
    def isPalindrome(self, s: str) -> bool:

        # my solution
        p = []
        for ch in s:
            if True == ch.isalnum():
                p.append(ch)
        for i in range(len(p) // 2):
            if  p[i].lower() != p[len(p) - i - 1].lower():
                    return False
        return True
        
            