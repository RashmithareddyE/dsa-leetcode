class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result=[]
        ans=[]
        def solve(i):
            if i==len(nums):
                result.append(ans.copy())
                return
            ans.append(nums[i])
            solve(i+1)
            ans.pop()
            solve(i+1)

        solve(0)
        return result
