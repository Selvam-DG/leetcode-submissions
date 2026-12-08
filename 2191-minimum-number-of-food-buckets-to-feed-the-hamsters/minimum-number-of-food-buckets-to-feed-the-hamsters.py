class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        hamsters = list(hamsters)
        n = len(hamsters)
        count = 0

        for i in range(n):
            if hamsters[i] != 'H':
                continue

            # Already fed by the left bucket
            if i > 0 and hamsters[i - 1] == 'B':
                continue

            # Prefer placing a bucket on the right
            elif i + 1 < n and hamsters[i + 1] == '.':
                hamsters[i + 1] = 'B'
                count += 1

            # Otherwise, place a bucket on the left
            elif i > 0 and hamsters[i - 1] == '.':
                hamsters[i - 1] = 'B'
                count += 1

            # Impossible to feed this hamster
            else:
                return -1

        return count