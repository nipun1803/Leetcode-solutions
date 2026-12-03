class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        res=0
        cnt=0
        for i in nums:
            if i==0:
                cnt=0
            else:
                cnt+=1
            if res<cnt:
                res=cnt
        return res