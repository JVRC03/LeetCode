
from collections import deque

class Solution:
    def minStepsToTarget(self, mat: list[list[int]], k: list[int]) -> int:
        m, n = len(mat), len(mat[0])

        q = deque()
        vis = [[False] * n for _ in range(m)]

        # Up, Right, Down, Left
        directions = [
            (-1, 0, 1),
            (0, 1, 2),
            (1, 0, 4),
            (0, -1, 8)
        ]

        # Add all valid boundary entry cells
        for i in range(m):
            for j in range(n):
                mask = mat[i][j]

                if (i == 0 and mask & 1) or \
                   (j == n - 1 and mask & 2) or \
                   (i == m - 1 and mask & 4) or \
                   (j == 0 and mask & 8):

                    q.append((i, j, 1))
                    vis[i][j] = True

        while q:
            r, c, steps = q.popleft()

            if r == k[0] and c == k[1]:
                return steps

            mask = mat[r][c]

            for dr, dc, bit in directions:
                nr, nc = r + dr, c + dc

                if mask & bit and 0 <= nr < m and 0 <= nc < n:
                    if not vis[nr][nc]:
                        vis[nr][nc] = True
                        q.append((nr, nc, steps + 1))

        return -1
