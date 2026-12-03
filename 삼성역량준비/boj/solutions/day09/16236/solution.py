'''
N공간,물고기 M마리와 아기상어 1마리 / 격자 한칸에 최대 1마리
아기상어 크기: 2, 1초에 상하좌우 한칸씩 이동
가는 방향에 큰 물고기 있으면 못지나감
작은 물고기만 먹기 가능 / 크기가 같으면 먹진 않고 지나감

아기 상어가 어디로 이동할지 결정하는 방법
- 더 이상 먹을 수 있는 물고기가 공간에 없다면 엄마에게 도움을 요청
- 먹을 수 있는 물고기가 1마리라면, 그 물고기를 먹으러
- 먹을 수 있는 물고기가 1마리보다 많다면, 거리가 가장 가까운 물고기를 먹으러

거리 = 지나야하는 칸의 개수의 최솟값
거리가 가까운 물고기가 많다면, 가장 위에, 가장 왼쪽에 (r, c) 최소
아기 상어의 이동은 1초 걸리고, 먹으면 빈칸

자신의 크기와 같은 수의 물고기를 먹을 때 마다 크기가 1 증가
몇 초 동안 엄마에게 도움을 요청하지 않고 물고기를 잡아먹을 수 있는지
'''
from collections import deque

N = int(input())
sea = [list(map(int, input().split())) for _ in range(N)]
size = 2    # 상어 사이즈
r, c = 0, 0 # 상어 위치
for i in range(N):
    for j in range(N):
        if sea[i][j] == 9:
            r, c = i, j
            sea[i][j] = 0 #9제외

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

# 경로로 갈 수 있는지 없는지
def bfs(r, c, size):
    visited = [[False]*N for _ in range(N)]
    q = deque()
    candidates = []

    # 시작 위치
    q.append((r, c, 0))
    visited[r][c] = True

    while q:
        r, c, dist = q.popleft()

        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]

            if 0 <= nr < N and 0 <= nc < N:
                if not visited[nr][nc]:

                    if size >= sea[nr][nc]:
                        visited[nr][nc] = True
                        q.append((nr, nc, dist+1))
                        
                        if size > sea[nr][nc] and sea[nr][nc] != 0:
                            candidates.append((dist+1, nr, nc))

    return candidates

food = 0
time = 0

while True:
    candidates = bfs(r, c, size)

    if not candidates:
        break

    dist, nr, nc = min(candidates)
    r, c = nr, nc   # 1. 상어 위치 갱신
    sea[nr][nc] = 0 # 2. 먹은 물고기 제거
    time += dist    # 3. 이동 시간 누적
    food += 1       # 4. 먹은 물고기 수 증가
    
    if size == food:# 5. 상어 성장 조건 확인
        size += 1
        food = 0
        
print(time)
