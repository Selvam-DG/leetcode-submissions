class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)

        for i, char in enumerate(s):
            if char.isdigit():
                s[i] = chr(ord(s[i - 1]) + int(char))
        
        return ''.join(s)