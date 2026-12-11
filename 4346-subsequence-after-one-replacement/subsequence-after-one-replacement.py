class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        n = len(s)
        p0 = p1 = 0

        for c in t:
            # Match using an already available replacement state
            if p1 < n and s[p1] == c:
                p1 += 1

            # Use the replacement at the current character
            p1 = max(p1, p0 + 1)

            # Match without replacement
            if p0 < n and s[p0] == c:
                p0 += 1

            if p1 == n:
                return True

        return p1 == n