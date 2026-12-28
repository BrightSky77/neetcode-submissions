class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rot_q = deque([])
        n = len(grid)
        m = len(grid[0])
        fresh_org = 0
        dy = [-1,1,0,0]
        dx = [0,0,1,-1]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    rot_q.append((i,j))
                elif grid[i][j] == 1:
                    fresh_org += 1
        # if len(rot_q) == 0:
        #     return 0
        if fresh_org == 0:
            return 0
        
        ans = 0
        while rot_q:
            ans += 1
            for _ in range(len(rot_q)):
                row,col = rot_q.popleft()
                for k in range(4):
                    ny = dy[k] + row 
                    nx = dx[k] + col
                    if 0<=ny<n and 0<=nx<m and grid[ny][nx] == 1:
                        grid[ny][nx] = 2
                        rot_q.append((ny,nx))
                        fresh_org -= 1 
                if fresh_org == 0:
                    return ans
        
        return -1



