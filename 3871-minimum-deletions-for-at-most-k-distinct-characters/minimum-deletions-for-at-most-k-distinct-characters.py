class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        chars = [0]*26


        for char in s:
            chars[ord(char) - ord('a')] += 1
        
        chars.sort()
        ans = 0
        for i in range(26-k):
            ans += chars[i]
        return ans

