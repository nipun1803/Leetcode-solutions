class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        x = list(heights)
        x.sort()
        cnt = 0
        for i in range(len(x)):
            if heights[i] != x[i]:
                cnt += 1
        return cnt