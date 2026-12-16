class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        result=[]
        ans=[]
        nums.sort()
        def solve(i):
            if i==len(nums):
                result.append(ans.copy())
                return
            ans.append(nums[i])
            solve(i+1)
            ans.pop()
            while i+1<len(nums) and nums[i+1]==nums[i]:
                i+=1


            solve(i+1)
        solve(0)
        return result