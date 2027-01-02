import heapq

class Solution:
    def secondHighest(self, s: str) -> int:
        # tc: o(n) sc: o(1)
        heap = []
        nums = set()

        for ch in s:
            if not ch.isdigit() or ch in nums:
                continue

            nums.add(ch)
            heapq.heappush(heap, -int(ch))

        if len(heap) < 2:
            return -1

        heapq.heappop(heap)
        return -heapq.heappop(heap)
