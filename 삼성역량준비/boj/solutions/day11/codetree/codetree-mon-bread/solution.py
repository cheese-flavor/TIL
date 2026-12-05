'''
빵구하기 m명 / 각자 m분에 출발해서 이동 -> 편의점 모두 다름 / n x n 격자 위

1분동안 3가지 일
1. 편의점 방향으로 1칸 이동(최단거리 기준) / 여러개면 ↑, ←, →, ↓
2. 도착시, 해당 편의점에 멈춤 -> 다른 사람들은 못지나감 (다음분 부터)
3. t분, t < m 이면 => t번 사람은 자신이 가고픈 편의점과 가까운 베캠이 들어감
   - 여러개면 행, 열이 작은 순서로 들어감 (이동시간 소요 x)
   - 베캠으로 이동 불가 (1회용 / 지나감도 안됨)
모든 사람이 편의점에 도착하는 시간

편의점과 가장 가까운 베켐부터 시작 (배켐을 먼저짜서 출발지 확보)
이미 활용한 공간은 -1로 바꾸자 / 편의점번호는 2부터 시작 / 사람은 0부터 (2차이)

'''
from collections import deque

N, M = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]

store = []
for _ in range(M):
    r, c = map(int, input().split())
    store.append((r-1, c-1))
people, basecamp = [], []  #편의점번호 사람번호 통일

dr = [-1, 0, 0, 1]
dc = [0, -1, 1, 0]

def bfs(r, c):
    # 거리 배열 생성
    dist = [[-1] * N for _ in range(N)]
    dist[r][c] = 0
    q = deque([(r, c)])

    while q:
        r, c = q.popleft()

        # 4방향 탐색
        for d in range(4):
            nr, nc = r + dr[d], c + dc[d]

            if (0 <= nr < N and 0 <= nc < N and
                board[nr][nc] != -1 and dist[nr][nc] == -1):
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))

    return dist


time = 0
arrived = 0

while arrived < M:
    time += 1

    # 1. 기존 사람 이동
    for i in range(len(people)):

        # 현재 사람 위치
        r, c = people[i]

        # 목적지 편의점 위치
        sr, sc = store[i]

        # 이미 도착한 사람 제외
        if (r, c) == (sr, sc):
            continue

        # 편의점 기준 최단거리 계산
        dist = bfs(sr, sc)

        min_dist = float('inf')
        next_r, next_c = r, c

        # 4방향 탐색
        for d in range(4):
            nr, nc = r + dr[d], c + dc[d]

            if (0 <= nr < N and 0 <= nc < N
                and dist[nr][nc] != -1):

                if dist[nr][nc] < min_dist:
                    min_dist = dist[nr][nc]
                    next_r, next_c = nr, nc

        # 사람 위치 갱신
        people[i] = (next_r, next_c)

    # 2. 도착한 편의점 처리
    for i in range(len(people)):
        r, c = people[i]

        if people[i] == store[i] and board[r][c] != -1:
            arrived += 1
            board[r][c] = -1

    # 3. 신규 사람 베이스캠프 배정
    if time <= M:
        sr, sc = store[time-1]
        dist = bfs(sr, sc)

        min_dist = float('inf')

        # 전체 격자 탐색
        for i in range(N):
            for j in range(N):
                if board[i][j] == 1 and dist[i][j] != -1:
                    if dist[i][j] < min_dist:
                        min_dist = dist[i][j]
                        br, bc = i, j

        people.append((br, bc))
        board[br][bc] = -1

print(time)
