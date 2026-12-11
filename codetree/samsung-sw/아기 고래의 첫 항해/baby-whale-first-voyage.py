'''
NN 격자, 바다 0, 암초 1 (i, j) -> -1씩 해야될듯?
r, c, d -> 상 1, 하 2, 좌 3, 우 4

2단계 반복
1. 인접탐험 (인접칸중 방문하지 않은 칸이 있다면)
- 현재 바라보는 방향으로 직진
- 좌회전 후 직진
- 우회전 후 직진
- 180도 후 직진

2. 가장 가까운 이동 (근처에 없을 때, 가장 가까운 칸) -> 남은 칸들 리스트업해서
- 최소이동 횟수로 (암초는 여전히 불가)
- 가장 가까운 칸이 여러개면 -> 행 작은 -> 열 작은
- 좌 하 우 상 순서로 우선순위 / 도착 후 바라보는 방향이 마지막 이동 방향으로 갱신
'''
from collections import deque
N, r, c, wd = map(int, input().split())
wr, wc = r-1, c-1

# 방향 수정 -> 0 위, 1 오, 2 아래, 3 왼
if wd == 1:
    wd = 0
elif wd == 4:
    wd = 1

sea = [list(map(int, input().split())) for _ in range(N)]

total = N**2
for i in range(N):
    total -= sum(sea[i])

result = []
result.append((wr, wc))

visited1 = [[False]*N for _ in range(N)] #전체 확인용
visited1[wr][wc] = True
dr, dc = [-1, 0, 1, 0], [0, 1, 0, -1]


# bfs 최소거리
def bfs(sr, sc, sd):

    visited2 = [[False] * N for _ in range(N)]
    candidates = []

    q = deque()
    q.append((sr, sc, sd, 0))
    visited2[sr][sc] = True

    while q:
        r, c, d, dist = q.popleft()

        # 실제로 탐험하지 않은 바다라면 목적지 후보
        if not visited1[r][c]:
            candidates.append((dist, r, c, d))

        # 좌, 하, 우, 상
        for nd in (3, 2, 1, 0):
            nr, nc = r + dr[nd], c + dc[nd]

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            if visited2[nr][nc] or sea[nr][nc] == 1:
                continue

            visited2[nr][nc] = True
            q.append((nr, nc, nd, dist+1))

    if not candidates:
        return None

    candidates.sort(key=lambda x: (x[0], x[1], x[2]))
    return candidates[0]
        

# 메인 반복문
while len(result) < total:

    #1. 인접이동
    while True:
        moved = False

        for d in (wd, (wd-1)%4, (wd+1)%4, (wd+2)%4):

            nr, nc = wr + dr[d], wc + dc[d]

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            if visited1[nr][nc] or sea[nr][nc] == 1:
                continue

            wr, wc, wd = nr, nc, d
            visited1[wr][wc] = True
            result.append((wr, wc))

            moved = True
            break

        if not moved:
            break

    if len(result) == total:
        break

    # 2. 가장 가까운 미방문 바다 탐색
    nxt = bfs(wr, wc, wd)

    if nxt is None:
        break

    dist, wr, wc, wd = nxt
    visited1[wr][wc] = True
    result.append((wr, wc))


# 최종출력시 각각 1씩 증가해서
for r, c in result:
    print(r+1, c+1)
