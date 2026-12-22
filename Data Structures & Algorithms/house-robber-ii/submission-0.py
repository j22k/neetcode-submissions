class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        def rob_linear(houses: list[int]) -> int:
            prev2 = 0  # max money up to i - 2
            prev1 = 0  # max money up to i - 1
            
            for money in houses:
                curr = max(prev1, prev2 + money)
                prev2 = prev1
                prev1 = curr
                
            return prev1

        # Compare robbing houses [0 ... n-2] vs [1 ... n-1]
        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
