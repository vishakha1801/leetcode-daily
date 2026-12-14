import heapq
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # three elements: how to maximize product
        # it is always possible to get a +ve product
        # if number of zeroes in triad > 1 return 0
        # goal is to maximize the mod of three numbers
        # just choose the two largest numbers
        heap = []
        zeroes = 0

        for num in nums:
            if num == 0:
                zeroes += 1
            else:
                heapq.heappush(heap, -abs(num))

        if len(heap) < 2:
            return 0

        first = -heapq.heappop(heap)
        second = -heapq.heappop(heap)

        return first * second * 10**5
