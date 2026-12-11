'''
NN 격자, (1,1)시작 / 먼지는 1~100 사이 / 1)먼지 2)빈칸 3)물건
로봇청소기 초기값 / L 테스트 과정

1. 청소기 이동
- 이동거리가 가장 가까운 오염 격자로 이동
- 물건 또는 청소기 위치는 불가
- 상하좌우로 인접한 격자 한칸씩 -> 최소이동
- 2개이상 경로시 -> 행 번호가 작은 -> 열 번호가 작은

2. 청소
- 바라보는 방향 기준 본인 격자, 왼쪽 격자, 위쪽, 오른쪽
- 먼지량이 가장 큰 방향에서 청소 시작 / 최대 먼지량 20
- 합이 같은 방향이 여러개이면 -> 오른쪽 아래쪽 왼쪽 위쪽 방향 우선순위
- 청소기마다 순서대로 진행

3. 먼지축적
- 먼지가 있는 모든 격자 동시에 5 추가

4. 먼지 확산
- 깨끗한 격자에 주변 4방향 격자의 먼지량 합을 10으로 나눈 값만큼 먼지 확산
- 확산은 동시에 (새 배열 써야겠다)

5. 출력
- 전체공간의 총 먼지량 출력
- 먼지 없으면 0을 출력, 테스트 과정 종료
'''
from collections import deque

N, K, L = map(int, input().split())
space = [list(map(int, input().split())) for _ in range(N)]
robot = []
for _ in range(K):
    r, c = map(int, input().split())
    robot.append((r-1, c-1))

dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]

def bfs(rr, cc, occupied):

    dist = [[-1] * N for _ in range(N)]

    q = deque([(rr, cc)])
    dist[rr][cc] = 0

    while q:
        r, c = q.popleft()

        for d in range(4):
            nr, nc = r + dr[d], c + dc[d]

            if 0 <= nr < N and 0 <= nc < N:

                if dist[nr][nc] != -1:
                    continue

                if space[nr][nc] == -1:
                    continue

                if (nr, nc) in occupied:
                    continue

                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))

    return dist


# 메인 본문
for _ in range(L):

    # 1. 로봇 이동
    occupied = set(robot)

    for idx in range(len(robot)):

        rr, cc = robot[idx]

        # 현재 이동할 로봇의 위치 제외
        occupied.remove((rr, cc))

        # BFS는 로봇마다 한 번만 실행
        dist = bfs(rr, cc, occupied)

        candidate = []

        for r in range(N):
            for c in range(N):

                if space[r][c] > 0 and dist[r][c] != -1:
                    candidate.append((dist[r][c], r, c))
        
        if candidate:
            distance, nr, nc = min(candidate, key=lambda x: (x[0], x[1], x[2]))

            robot[idx] = (nr, nc)

        occupied.add(robot[idx])


    #2. 청소
    for r, c in robot:

        value, clean = -1, []

        for i in range(4):
            semi = min(20, space[r][c])
            rc = [(r, c)]

            for d in range(4):

                if d == (i + 2) % 4:
                    continue

                nr, nc = r + dr[d], c + dc[d]

                if 0 <= nr < N and 0 <= nc < N:
                    if space[nr][nc] != -1:

                        semi += min(20, space[nr][nc])
                        rc.append((nr, nc))

            if semi > value:
                value = semi
                clean = rc
        
        # 방향 탐색이 모두 끝난 후 실제 청소
        for i, j in clean:
            space[i][j] = max(0, space[i][j] - 20)

    #3. 먼지 축적
    for r in range(N):
        for c in range(N):
            if space[r][c] > 0:
                space[r][c] += 5
    
    #4. 먼지 확산
    next_space = [[0]*N for _ in range(N)]
    for r in range(N):
        for c in range(N):

            if space[r][c] == 0:
                spread = 0

                for d in range(4):
                    nr, nc = r + dr[d], c + dc[d]

                    if 0 <= nr < N and 0 <= nc < N and space[nr][nc] > 0:
                        spread += space[nr][nc]
                
                next_space[r][c] += (spread//10)

            else:
                next_space[r][c] = space[r][c]

    space = [row[:] for row in next_space]

    #5. 총 먼지 출력
    total = 0
    for r in range(N):
        for c in range(N):
            if space[r][c] > 0:
                total += space[r][c]
    
    print(total)

    if total == 0:
        break










