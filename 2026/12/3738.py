class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # dp telltale: longest something + current decisions depend on past ones
        # state -> transition -> base case -> soln 
        # can use 2 d array to account for replacements 
        n = len(nums)

        dp = [[1, 1] for _ in range(n)]
        ans = 1 

        for i in range(1, n): 
            dp[i][1] = 2 
        
            if nums[i] >= nums[i-1]:
                    dp[i][0] = dp[i-1][0] + 1
                    dp[i][1] = dp[i-1][1] + 1

            # replace previous element to connect both sides
            if i >= 2 and nums[i] >= nums[i-2]:
                dp[i][1] = max(dp[i][1], dp[i-2][0] + 2)

            # either keep current or replace current
            ans = max(ans, dp[i][1], dp[i-1][0] + 1)

        return ans
