class Solution:
    def combinationSum(self, candidates, target):

        result = []

        def solve(index, current, target):

            # Target reached
            if target == 0:
                result.append(current.copy())
                return

            # Target exceeded
            if target < 0:
                return

            for i in range(index, len(candidates)):

                current.append(candidates[i])

                solve(i, current, target - candidates[i])

                # Backtracking
                current.pop()

        solve(0, [], target)

        return result