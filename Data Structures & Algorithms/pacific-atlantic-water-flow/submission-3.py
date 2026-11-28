class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS = len(heights)
        COLS = len(heights[0])
        pacific = set()
        atlantic = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        res = []

        def invalid_cell(r, c):
            return r < 0 or r >= ROWS or c < 0 or c >= COLS

        def dfs(r, c, visited):
            if (r, c) in visited:
                return

            visited.add((r, c))

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if not invalid_cell(nr, nc) and heights[nr][nc] >= heights[r][c]:
                    dfs(nr, nc, visited)
            return

        for c in range(COLS):
            dfs(0, c, pacific)
            dfs(ROWS-1, c, atlantic)
        for r in range(ROWS):
            dfs(r, 0, pacific)
            dfs(r, COLS-1, atlantic)

        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pacific and (r,c) in atlantic:
                    res.append((r,c))
        return res