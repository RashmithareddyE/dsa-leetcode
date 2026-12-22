class Solution:
    def partition(self, s: str) -> list[list[str]]:
        result=[]
        def solve(index,path):
            if index==len(s):
                result.append(path[:])
                return
            for i in range(index,len(s)):
                substring=s[index:i+1]
                if substring==substring[::-1]:
                    path.append(substring)
                    solve(i+1,path)
                    path.pop()
        solve(0,[])
        return result        
        