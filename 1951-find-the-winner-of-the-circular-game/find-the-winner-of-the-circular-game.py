class Solution:
    def findTheWinner(self, n: int, k: int) -> int:

        def answer(n,k):

            if n==1:

                return 0

            return (answer(n-1,k)+k)%n

        return answer(n,k)+1