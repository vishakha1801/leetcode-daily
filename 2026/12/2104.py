class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # todo: optimal soln O(n)
        total = 0

        for i in range(len(nums)):
            smallest = largest = nums[i]

            for j in range(i + 1, len(nums)):
                if nums[j] < smallest:
                    smallest = nums[j]
                elif nums[j] > largest:
                    largest = nums[j]

                total += largest - smallest

        return total
