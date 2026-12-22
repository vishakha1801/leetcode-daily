class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqMap = {}

        for c in s:
            freqMap[c] = freqMap.get(c, 0) + 1

        # Sort at most 26 frequencies, so the overall runtime is O(n).
        freq = sorted(freqMap.values())

        size = len(freq)
        count = 0
        for i in range(size - k):
            count += freq[i]

        return count
