class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = r

        while l < r:
            mid = (l + r)//2
            daysNeeded, currCap = 1, mid
            for w in weights:
                if currCap < w:
                    daysNeeded += 1
                    currCap = mid
                currCap -= w
            if daysNeeded > days:
                l = mid + 1
            else:
                r = mid
        return l