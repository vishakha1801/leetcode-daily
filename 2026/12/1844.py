class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        size = len(s)

        for i in range(size):
            if i % 2 == 0:
                continue
            else:
                value = ord(s[i-1])
                value = value + int(s[i])
                newChar = chr(value)
                s[i] = newChar

        return "".join(s)
