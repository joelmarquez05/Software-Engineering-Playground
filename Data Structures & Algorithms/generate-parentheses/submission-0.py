
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        combination = []

        def backtrack(opened, closed):
            if opened == n and closed == n:
                res.append("".join(combination))
                return

            if opened < n:
                combination.append("(")
                backtrack(opened+1, closed)
                combination.pop()

            if closed < opened:
                combination.append(")")
                backtrack(opened, closed+1)
                combination.pop()

        backtrack(0,0)
        return res
