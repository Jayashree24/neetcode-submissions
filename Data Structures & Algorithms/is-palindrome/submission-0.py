class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = ""
        for i in s:
            i = i.lower()
            if ord(i) in range(ord('a'), ord('z')+1) or ord(i) in range(ord('0'), ord('9')+1):
                t += i

        f = 0
        b = len(t) - 1
        while f <= b:
            if t[f] != t[b]:
                return False
            f += 1
            b -= 1
        return True
        