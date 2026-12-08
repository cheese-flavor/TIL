'''
NN 격자, M인 정육면체 시간의 벽, 빈공간 0, 장애물 1
1. 미지의 공간의 평면도: 위에서 본 전체 맵
2. 시간의 벽 단면도: 시간의 벽의 윗면과 동서남북 네면의 단면도

시작: 시간의 벽 윗면 / 타임머신 위치 2가 추가로 표시
미지의 공간 평면도에 시간의 벽 위치 3, 탈출구 4(단 한칸만 이어짐)

바닥에 F개의 시간이상현상 존재
- 매 v의 배수 턴마다 방향 d로 한칸씩 확산 / 기존의 시간이상도 그대로
- 장애물과 탈출구 없는 빈공간에 확산, 더이상 확산 불가면 멈춤
- 모든 시간 이상 독립적, 동시에 확산
- 방향 동 서 남 북

매턴 타임머신 상하좌우로 한칸씩 이동 가능 -> 장애물과 시간 이상 피해 탈출구까지 도달
최소 턴수를 출력 / 탈출 불가면 -1 출력
순서: 시간 이상현상 -> 타임머신 이동
'''

from collections import deque

N, M, F = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]
wall = [[list(map(int, input().split())) for _ in range(M)] for _ in range(5)] #m만큼 5면
problem = [list(map(int, input().split())) for _ in range(F)]
dr = [0, 0, 1, -1]
dc = [1, -1, 0, 0]

# 타임머신 시작 위치
sr, sc = -1, -1

for r in range(M):
    for c in range(M):
        if wall[4][r][c] == 2:
            sr, sc = r, c
            break

# 시간의 벽 좌상단 위치
wr, wc = -1, -1

for r in range(N):
    for c in range(N):
        if board[r][c] == 3:
            wr, wc = r, c
            break

    if wr != -1:
        break

er, ec = -1, -1
ef = -1

for r in range(N):
    for c in range(N):

        if board[r][c] == 3:

            for d in range(4):
                nr, nc = r+dr[d], c+dc[d]

                if 0 <= nr < N and 0 <= nc < N:
                    if board[nr][nc] == 0:

                        er, ec = nr, nc
                        ef = d

# 시간의 벽 BFS 목적지 설정
tr = M-1

if ef == 0:
    tc = M-1-(er-wr)

elif ef == 1:
    tc = er-wr

elif ef == 2:
    tc = ec-wc

elif ef == 3:
    tc = M-1-(ec-wc)

def spread():
    danger = [[float('inf')] * N for _ in range(N)]

    for r, c, d, v in problem:
        time = 0
        danger[r][c] = 0

        while True:
            nr, nc = r+dr[d], c+dc[d]
            if 0<= nr < N and 0<= nc < N:
                if board[nr][nc] != 0:
                    break

                time += v
                danger[nr][nc] = min(danger[nr][nc], time)
                r, c = nr, nc

            else:
                break
       
    return danger


def move_face(f, r, c, d):

    nr, nc = r+dr[d], c+dc[d]

    # 1. 같은 면 내부에서 이동
    if 0 <= nr < M and 0 <= nc < M:
        return f, nr, nc

    # 2. 윗면 -> 옆면
    if f == 4:

        if d == 0:
            return 0, 0, M-1-r

        elif d == 1:
            return 1, 0, r

        elif d == 2:
            return 2, 0, c

        else:
            return 3, 0, M-1-c

    # 3. 옆면 -> 윗면
    if d == 3:

        if f == 0:
            return 4, M-1-c, M-1

        elif f == 1:
            return 4, c, 0

        elif f == 2:
            return 4, M-1, c

        else:
            return 4, 0, M-1-c

    # 4. 옆면 -> 다른 옆면
    right = [3, 2, 0, 1]
    left = [2, 3, 1, 0]

    if d == 0:
        return right[f], r, 0

    elif d == 1:
        return left[f], r, M-1

    # 5. 옆면 아래로 벗어나는 경우
    return None


def wall_bfs():

    visited = [
        [[False] * M for _ in range(M)]
        for _ in range(5)
    ]

    q = deque([(4, sr, sc, 0)])
    visited[4][sr][sc] = True

    while q:

        f, r, c, time = q.popleft()

        # 바닥 연결 지점에 도착
        if (f, r, c) == (ef, tr, tc):
            return time

        for d in range(4):

            # 다음 면 및 좌표 계산
            nxt = move_face(f, r, c, d)

            if nxt is None:
                continue

            nf, nr, nc = nxt

            # 방문 여부 확인
            if visited[nf][nr][nc]:
                continue

            # 장애물 확인
            if wall[nf][nr][nc] == 1:
                continue

            visited[nf][nr][nc] = True

            q.append((nf, nr, nc, time+1))

    return -1

def board_bfs(r, c, time):

    visited = [[False] * N for _ in range(N)]

    q = deque([(r, c, time)])
    visited[r][c] = True

    while q:

        r, c, time = q.popleft()

        # 최종 탈출구 도착
        if board[r][c] == 4:
            return time

        for d in range(4):
            nr, nc = r+dr[d], c+dc[d]

            # 경계 검사
            if not (0 <= nr < N and 0 <= nc < N):
                continue

            # 방문 여부
            if visited[nr][nc]:
                continue

            # 빈칸 또는 탈출구만 이동 가능
            if board[nr][nc] not in (0, 4):
                continue

            # 시간 이상 현상 검사
            if time+1 >= danger[nr][nc]:
                continue

            visited[nr][nc] = True

            q.append((nr, nc, time+1))

    return -1

time = 0

# 1. 시간 이상 현상 사전 계산
danger = spread()

# 2. 시간의 벽 탈출 시간 계산
time = wall_bfs()

# 3. 시간의 벽을 탈출하지 못했다면 종료
if time == -1:
    print(-1)

else:

    # 4. 옆면에서 바닥으로 이동
    time += 1

    # 5. 바닥 연결 지점이 이미 위험한지 확인
    if time >= danger[er][ec]:
        print(-1)

    else:

        # 6. 최종 탈출
        answer = board_bfs(er, ec, time)

        print(answer)