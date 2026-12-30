class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freqMap = {}

        for s in arr:
            freqMap[s] = freqMap.get(s, 0) + 1

        for s in arr:
            if freqMap[s] == 1:
                k -= 1
                if k == 0:
                    return s

        return ""
