'''
r, c 격자 (1, 1)부터 / 북쪽으로만 숲에 진입
총 k명 정령 골램타고 숲 탐색 -> 골렘 십자모양 (중앙칸 포함 5칸)
중앙 제외 4칸 중 한칸은 골렘의 출구 (탑승은 자유롭게, 내릴때만 정해진 곳으로)
i번째로 탐색 -> c열이 되도록 내려옴 / 출구는 di = (0~3, 북 동 남 서)

숲 탐색의 우선순위 (숲 바깥도 동일) / 더 이상 못 움직일때까지
1. 남쪽으로 한칸 (비어있을 때)
2. 안되면 서쪽방향으로 한칸 옮겨서 내려감 / 출구가 반시계방향 이동/ 골렘 기준 칸이 비어있으면
3. 1과 2가 안되면 동쪽방향으로 한칸 옮겨서 내려감 / 출구 시계방향 이동
4. 골렘 - 가장 남쪽에 도달해 더 이상 이동 불가면 
   -> 정령은 상하좌우 인접칸으로 이동 가능.
   -> 만약 현재 위치하고 있는 골렘 출구과 다른 골렘과 인접하다면, 해당 출구를 통해 다른 골렘으로 이동
5. 정령은 갈 수 있는 모든 칸중 가장 남쪽으로 이동하고 종료

정령의 최종위치의 행번호 합 -> 누적
최대한 남쪽으로 이동했지만, 여전히 숲을 벗어났으면 다음골렘부터 새롭게 시작 / 최종위치 미포함
'''

from collections import deque

N, M, K = map(int, input().split())
gollem = []

for _ in range(K):
    c, d = map(int, input().split()) 
    gollem.append((c-1, d))

board = [[0] * M for _ in range(N+3)]
exit_board = [[False] * M for _ in range(N+3)]

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]
answer = 0

# 이동 방향 검사
def can_move(r, c):
    # 중심 및 상하좌우 4칸 검사
    for d in range(4):
        nr, nc = r+dr[d], c+dc[d]

        if not (0 <= nr < N+3 and 0 <= nc < M):
            return False

        if board[nr][nc] != 0:
            return False

    return True

# 정령 남쪽으로의 이동
def bfs(r, c):

    visited = [[False] * M for _ in range(N+3)]
    q = deque([(r, c)])
    visited[r][c] = True

    max_r = r

    while q:

        # 1. 큐에서 현재 좌표 꺼내기
        r, c = q.popleft()

        # 2. max_r 갱신
        max_r = max(max_r, r)

        # 3. 상하좌우 탐색
        for d in range(4):
            nr, nc = r+dr[d], c+dc[d]

            # 4. 경계 검사
            if 0 <= nr < N+3 and 0 <= nc < M:
                if not visited[nr][nc] and board[nr][nc] != 0:
                    if board[nr][nc] == board[r][c] or exit_board[r][c]:
                        visited[nr][nc] = True
                        q.append((nr, nc))
    return max_r


# 골렘 실제 이동
for idx in range(K):

    c, d = gollem[idx]
    r = 1

    while True:

        # 1. 남쪽 이동
        if can_move(r+1, c):
            r += 1

        # 2. 서쪽 이동 후 남쪽 이동
        elif can_move(r, c-1) and can_move(r+1, c-1):
            r += 1
            c -= 1
            d = (d-1)%4

        # 3. 동쪽 이동 후 남쪽 이동
        elif can_move(r, c+1) and can_move(r+1, c+1):
            r += 1
            c += 1
            d = (d+1)%4

        else:
            break

    # 2. 숲 밖에 걸쳐 있다면 초기화
    if r-1 < 3:
        board = [[0] * M for _ in range(N+3)]
        exit_board = [[False] * M for _ in range(N+3)]
        continue
          
    board[r][c] = idx+1

    # 상하좌우 4칸에 골렘 번호 저장
    for i in range(4):
        nr, nc = r+dr[i], c+dc[i]
        board[nr][nc] = idx + 1

    # 출구 좌표 계산
    er, ec = r+dr[d], c+dc[d]
    exit_board[er][ec] = True

    answer += bfs(r, c) -2 # 행번호가 추가됨

print(answer)