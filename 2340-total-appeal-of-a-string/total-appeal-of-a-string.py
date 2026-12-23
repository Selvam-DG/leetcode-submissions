class Solution:
    def appealSum(self, s: str) -> int:


        last = [-1] * 26
        ans = 0
        n = len(s)

        for i, char in enumerate(s):
            c = ord(char) - ord('a')

            ans += (i - last[c]) * (n - i)

            last[c] = i

        return ans