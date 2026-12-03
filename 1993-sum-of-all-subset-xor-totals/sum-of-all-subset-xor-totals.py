class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        def f(ind,curr):
            if ind == len(nums):
                return curr
            include = f(ind+1,curr ^ nums[ind])
            exclude = f(ind+1,curr)
            return include+exclude
        return f(0,0)