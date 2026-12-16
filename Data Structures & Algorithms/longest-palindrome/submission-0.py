from collections import Counter

class Solution:
    def longestPalindrome(self, s: str) -> int:
        count = defaultdict(int)
        res = 0

        for char in s:
            count[char] += 1

            if count[char] % 2 == 0:
                res += 2
        for k,v in count.items():
            if v % 2 != 0:
                return res + 1
        return res 