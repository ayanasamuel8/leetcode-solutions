class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n, m = len(grid), len(grid[0])
        visited = [[False] * m for _ in range(n)]
        drxn = [[-1, 0], [0, -1], [1, 0], [0, 1]]
        ans = 0

        def in_bound(x, y):
            nonlocal n
            nonlocal m
            return 0 <= x < n and 0<= y < m

        def mark_visited(x, y):
            queue = deque()
            queue.append([x,y])

            while queue:
                x, y = queue.popleft()
                for dx, dy in drxn:
                    newx, newy = x + dx, y + dy
                    if in_bound(newx, newy) and grid[newx][newy] == '1' and not visited[newx][newy]:
                        visited[newx][newy] = True
                        queue.append([newx, newy])

        for i in range(n):
            for j in range(m):
                if not visited[i][j] and grid[i][j] == '1':
                    ans += 1
                    visited[i][j] = True
                    mark_visited(i, j)
        return ans