class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        cnt = 0
        for i in range(len(nums)):
            d = str(nums[i])
            if len(d)%2==0:
                cnt+=1
        return cnt
