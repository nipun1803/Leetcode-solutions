class Solution:
    def findTheWinner(self, n: int, k: int) -> int:
        ans = 0
        for i in range(2,n+1):
            ans = (ans+k)%i
        return ans+1
        # def answer(n,k):

        #     if n==1:

        #         return 0

        #     return (answer(n-1,k)+k)%n

        # return answer(n,k)+1