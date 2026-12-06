'''
N X M 격자, 모든 위치 포탑
각 포탑 공격력 -> 상황에 따라 up down
공격력 0 -> 포탑 부서져서 공격 X / 최초에 0인 포탑도 0

한턴에 4가지 액션, 총 k번 반복 / 0인 포탑이 1개가 되면 즉시 중지

1. 공격자 선정
- 공격력 > 0 가장 낮은 포탑이 공격자로 선정 / 핸디캡 적용으로 (N+M)만큼 증가
- 2개이상이면 -> 가장 최근에 공격한 포탑 -> 행열 합이 가장 큰 포탑 -> 열값이 가장 큰 포탑

2. 공격자 공격
- 자신을 제외한 가장 강한 포탑 공격
- 2개이상이면 -> 가장 오래된 -> 행열 합 가장 작은 -> 열값 가장 작은

2-1. 레이저 공격
- 상하좌우 4개 방향, 부서진 포탑 위치 지나기 X, 범위 넘으면 연결된 형태로
- 최단경로 공격(격자가 막힌 거 없는?) / 2개 이상 -> 우/하/좌/상 우선수위로 경로 선택
- 피해입은 포탑은 공격력만큼 줄어듬 / 경로에 있는 포탑들은 공격력/2 로 나뉜걸로 줄어듬

2-2 포탄 공격
- 경로가 존재하지않으면, 포탄투하
- 해당 위치 포탄 공격 그대로 -> 그 주변 공격/2 

3. 포탑 부서짐 = 0 이하면 부서짐

4. 포탑 정비
- 살아있는 포탑과 공격자 X, 공격 안받은 포탑은 공격력 1씩 증가

전체 과정 후 가장 강한 포탑 공격력 출력
'''
from collections import deque
N, M, K = map(int, input().split())

board = [list(map(int, input().split())) for _ in range(N)]
attack = [[0] * M for _ in range(N)]

# 레이저 공격 방향
dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]
tower = N*M

def select_towers():
    candidates = []

    # 1. 살아 있는 포탑 후보 저장
    for i in range(N):
        for j in range(M):
            if board[i][j] > 0:
                candidates.append((i, j))

    # 2. 생존 포탑 수 확인
    if len(candidates) <= 1:
        return None

    # 3. 우선순위에 따른 정렬
    candidates.sort(key=lambda x: (
        board[x[0]][x[1]],
        -attack[x[0]][x[1]],
        -(x[0] + x[1]),
        -x[1]
    ))
    # 4. 공격자와 공격 대상 좌표 반환
    a, b = candidates[0], candidates[-1]

    return a, b


def bfs(ar, ac, br, bc):
    visited = [[False] * M for _ in range(N)] #방문처리
    parent = [[None] * M for _ in range(N)] #지나가는 경로들

    q = deque([(ar, ac)])
    visited[ar][ac] = True

    while q:
        r, c = q.popleft()

        # 목적지 도착
        if (r, c) == (br, bc):
            path = []

            # 경로 역추적 구현
            while (r, c) != (ar, ac):
                path.append((r, c))
                r, c = parent[r][c]

            return path


        for d in range(4):
            nr, nc = (r + dr[d])%N, (c + dc[d])%M
            if not visited[nr][nc] and board[nr][nc] > 0:
                visited[nr][nc] = True
                parent[nr][nc] = (r, c)
                q.append((nr, nc))
                
    return None  

for turn in range(1, K+1):

    # 1. 공격자 및 공격 대상 선정
    result = select_towers()

    if result is None:
        break

    a, b = result
    ar, ac = a
    br, bc = b

    board[ar][ac] += N + M
    attack[ar][ac] = turn

    power = board[ar][ac]

    involved = set()
    involved.add(a)

    # 2. 공격
    path = bfs(ar, ac, br, bc)

    if path is not None:

        for r, c in path:

            if (r, c) == (br, bc):
                board[br][bc] -= board[ar][ac]

            else:
                board[r][c] -= (board[ar][ac] // 2)

            # involved에 좌표 추가
            involved.add((r, c))
    else:
        # 2-2. 포탄 공격

        # 공격 대상에게 전체 피해 적용
        board[br][bc] -= power
        involved.add((br, bc))

        # 주변 8방향 탐색
        for i in range(-1, 2):
            for j in range(-1, 2):
                nr, nc = (br+i)%N , (bc+j)%M
                if (i, j) != (0, 0):
                    if (nr, nc) != (ar, ac):
                        board[nr][nc] -= (board[ar][ac] // 2)
                        involved.add((nr, nc))


    # 3. 포탑 부서짐 처리
    # 이미 최신화 되어잇어서 처리 안해도 되지 않나?

    # 4. 포탑 정비
    count = 0

    for r in range(N):
        for c in range(M):

            if board[r][c] > 0:
                count += 1

                if (r, c) not in involved:
                    board[r][c] += 1

    # 5. 종료 조건
    if count < 2:
        break

answer = 0
for i in range(N):
    answer = max(answer, max(board[i]))

print(answer)