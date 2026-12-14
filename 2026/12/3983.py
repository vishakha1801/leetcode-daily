class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        a = 0
        b = 0
        n = len(s)

        for ch in t:
            # With at most one replacement
            if b < n and ch == s[b]:
                b = max(a + 1, b + 1)
            else:
                b = max(a + 1, b)

            # Without replacement
            if a < n and ch == s[a]:
                a += 1

            if b >= n:
                return True

        return b >= n
