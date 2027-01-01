# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # question is asking: find first bad version
        # optimizing linear -> binary search
        lo = 1
        hi = n

        while lo <= hi:
            mid = lo + (hi - lo) // 2

            if isBadVersion(mid):
                hi = mid - 1
            else:
                lo = mid + 1

        return lo
