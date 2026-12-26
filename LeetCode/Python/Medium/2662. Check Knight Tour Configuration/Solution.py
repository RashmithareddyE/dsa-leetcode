class Solution:
    def checkValidGrid(self, grid: list[list[int]]) -> bool:
        n = len(grid)
        if grid[0][0] != 0:
            return False

        moves = [
            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
            (1, -2), (1, 2), (2, -1), (2, 1),
        ]

        def dfs(r: int, c: int, exp: int) -> bool:
            if exp == n * n - 1:
                return True

            for dr, dc in moves:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == exp + 1:
                    if dfs(nr, nc, exp + 1):
                        return True
            return False

        return dfs(0, 0, 0)