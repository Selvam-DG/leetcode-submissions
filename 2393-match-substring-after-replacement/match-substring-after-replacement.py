class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        allowed = set(map(tuple, mappings))

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):

                if s[i + j] == sub[j]:
                    continue

                if (sub[j], s[i + j]) in allowed:
                    continue

                break
            else:
                return True

        return False