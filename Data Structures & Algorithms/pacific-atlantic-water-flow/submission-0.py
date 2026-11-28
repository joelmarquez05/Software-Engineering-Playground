class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        res = []
        ROWS = len(heights)
        COLS = len(heights[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def invalid_cell(r, c):
            return r < 0 or r >= ROWS or c < 0 or c >= COLS

        def dfs(r, c):
            if invalid_cell(r, c) or (r, c) in visited_cell:
                return False, False

            visited_cell.add((r, c))

            pacific_flow = r == 0 or c == 0
            atlantic_flow = r == ROWS - 1 or c == COLS - 1

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if not invalid_cell(nr, nc) and heights[nr][nc] <= heights[r][c]:
                    p, a = dfs(nr, nc)

                    pacific_flow = pacific_flow or p
                    atlantic_flow = atlantic_flow or a

            return pacific_flow, atlantic_flow

        for r in range(ROWS):
            for c in range(COLS):
                visited_cell = set()

                p, a = dfs(r, c)

                if p and a:
                    res.append([r, c])

        return res