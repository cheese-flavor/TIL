'''
바이러스는 활성 상태와 비활성 상태가 있다. 
모든 바이러스는 비활성 상태 
활성 -> 상하좌우로 인접한 모든 빈 칸으로 복제 = 1초
연구소의 바이러스 M개를 활성 상태로 변경

크기가 N×N 빈 칸, 벽, 바이러스 
활성 -> 비활성 바이러스  => 비활성 바이러스가 활성으로 변한다.
0은 빈 칸, 1은 벽, 2는 비활성 바이러스의 위치
'''
from collections import deque
N , M = map(int, input().split())
lab = [list(map(int, input().split())) for _ in range(N)]

viruses = []
empty = 0 #빈칸 생성

for r in range(N):
    for c in range(N):
        
        if lab[r][c] == 2:
            viruses.append((r, c))
            
        elif lab[r][c] == 0:
            empty += 1

dr = [-1, 0, 1, 0]
dc = [0, -1, 0, 1]

answer = float('inf')

def dfs(start, selected):
    global answer
    
    if len(selected) == M:
        answer = min(answer, bfs(selected))
        return

    for i in range(start, len(viruses)):
        dfs(i+1, selected + [viruses[i]])


def bfs(selected):
    visited = [[False]*N for _ in range(N)]
    q = deque()
    time, infected = 0, 0
    
    for r, c in selected:
        q.append((r, c, 0))
        visited[r][c] = True
    
    while q:
        r, c, dist = q.popleft()
        
        for d in range(4):
            nr, nc = r+dr[d], c+dc[d]
            if 0 <= nr < N and 0 <= nc < N and not visited[nr][nc]:
                
                if lab[nr][nc] != 1:
                    visited[nr][nc] = True
                    q.append((nr, nc, dist+1))
                    
                if lab[nr][nc] == 0:
                    infected += 1
                    time = dist +1
                    
    if infected == empty:
        return time
    else:
        return float('inf')
    
dfs(0, [])

if answer == float('inf'):
    print(-1)
else:
    print(answer)
