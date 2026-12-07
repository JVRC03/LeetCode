from collections import deque
class Solution:
    def minStepsToTarget(self, mat: list[list[int]], k: list[int]):
        q = deque([])
        jvrc = 1
         
        vis, waste = [], []
        for i in range(len(mat)):
            vis.append([0] * len(mat[0]))
            waste.append([0] * len(mat[0]))
    
        for i in range(len(mat)):
            for j in range(len(mat[0])):
                s = bin(mat[i][j])
                s = s[2:]
                if len(s) < 4:
                    diff = 4 - len(s)
                    s = ('0' * diff) + s
                s = s[::-1]

                if i == 0:
                    if j == 0:
                        if s[0] == '1' or s[3] == '1':
                            q.append([i, j])
                            waste[i][j] = 1
                    elif j == len(mat[0]) - 1:
                        if s[0] == '1' or s[1] == '1':
                            q.append([i, j])
                            waste[i][j] = 1
                    else:
                        if s[0] == '1':
                            q.append([i, j])
                            waste[i][j] = 1
                
                if waste[i][j] == 0 and i == len(mat) - 1:
                    if j == 0:
                        if s[3] == '1' or s[2] == '1':
                            q.append([i, j])
                            waste[i][j] = 1
                    elif j == len(mat[0]) - 1:
                        if s[1] == '1' or s[2] == '1':
                            q.append([i, j])
                            waste[i][j] = 1
                    else:
                        if s[2] == '1':
                            q.append([i, j])
                            waste[i][j] = 1
                if waste[i][j] == 0 and j == 0:
                    if s[3] == '1':
                        q.append([i, j])
                        waste[i][j] = 1
                if waste[i][j] == 0 and j == len(mat[0]) - 1:
                    if s[1] == '1':
                        q.append([i, j])
                        waste[i][j] = 1

        while len(q):
            c = len(q)

            for idx in range(c):
                pair = q.popleft()
                i, j = pair[0], pair[1]

                if i == k[0] and j == k[1]:
                    return jvrc      
                
                vis[i][j] = 1
                s = bin(mat[i][j])
                s = s[2:]
                if len(s) < 4:
                    diff = 4 - len(s)
                    s = ('0' * diff) + s
                s = s[::-1]

                if s[0] == '1' and i - 1 > -1 and vis[i - 1][j] == 0:
                    q.append([i - 1, j])
                    vis[i - 1][j] = 1
                
                if s[1] == '1' and j + 1 < len(mat[0]) and vis[i][j + 1] == 0:
                    q.append([i, j + 1])
                    vis[i][j + 1] = 1
                
                if s[2] == '1' and i + 1 < len(mat) and vis[i + 1][j] == 0:
                    q.append([i + 1, j])
                    vis[i + 1][j] = 1
                
                if s[3] == '1' and j - 1 > -1 and vis[i][j - 1] == 0:
                    q.append([i, j - 1])
                    vis[i][j - 1] = 1

            jvrc += 1

        return -1
        