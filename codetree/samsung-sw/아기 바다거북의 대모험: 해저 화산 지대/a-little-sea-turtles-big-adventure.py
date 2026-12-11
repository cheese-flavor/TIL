'''
M마리 거북이 -> 안식처 / NN 격자, 목적지 (N-1, N-1)에 있음
시뮬레이션 최대 100턴 / 각 턴당 4단계

1. 바다거북 이동
- ID가 작은 순서대로 이동(1부터 ~ M) / 최단 경로
- 이동방해요소: 산호초(1), 다른 살아있는 거북이, 열기에 굳은 화석
- 최단경로 여러개이면, 우 하 좌 상 순서로 우선순위
- 최단경로 미존재 -> 제자리에 멈춤
- 안식처 도착시 -> 지도에서 제외 / 해당 턴을 도착 시간

2. 화산 압력 증가
- 존재하는 모든 화산 마그마 압력 10 증가

3. 화산 분출 및 연쇄 반응 (분출 임계치(P)이상이면 분출)
- 열기전파: 임계치만큼 열기 발생 -> 4방향 -> 이전칸 열기의 절반씩, 산호초 또는 값이 0되면 멈춤
- 연쇄반응: 분출하지 않은 화산 중 압력+외부열기 >= 임계치면 즉시 분출 / 분출 연쇄
- 화석화: 살아있는 거북이 위치칸 열기합이 20이상 -> 화석 / 그자리에 고정 / 이동방해

4. 환경 초기화
- 모든 열기 정보 사라짐
- 분출(연쇄 포함) -> 마그마 압력 0으로 초기화

출력: 바다거북 ID 순서에 맞춰서 도착한 턴 번호 출력
'''
from collections import deque

N, M, K = map(int, input().split())

sea = [list(map(int, input().split())) for _ in range(N)]
turtle = [list(map(int, input().split())) for _ in range(M)]
vol = [list(map(int, input().split())) for _ in range(K)]

presure = [[0]*N for _ in range(N)]
t_map = [[-1]*N for _ in range(N)]
for idx in range(len(turtle)):
    r, c = turtle[idx]
    t_map[r][c] = idx

er, ec = N-1, N-1 #종료지점
dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]

def bfs(sr, sc):
    visited = [[False] * N for _ in range(N)]

    # 현재 행, 현재 열, 첫 이동 행, 첫 이동 열
    q = deque([(sr, sc, -1, -1)])
    #q = deque() / q.append((sr,sc, -1, -1))
    visited[sr][sc] = True

    while q:
        r, c, fr, fc = q.popleft()

        if (r, c) == (er, ec):
            return fr, fc

        for d in range(4):
            nr, nc = r + dr[d], c + dc[d]

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            if visited[nr][nc] or sea[nr][nc] == 1 or t_map[nr][nc] != -1:
                continue

            visited[nr][nc] = True

            # 출발점에서 처음 이동하는 경우
            if (r, c) == (sr, sc):
                q.append((nr, nc, nr, nc))

            # 이후에는 첫 이동 좌표 유지
            else:
                q.append((nr, nc, fr, fc))

    return None

def dfs(r, c, d, power):
    nr, nc, power = r + dr[d], c + dc[d], power//2

    if not (0 <= nr < N and 0 <= nc < N):
        return
        
    if sea[nr][nc] == 1 or power <= 0:
        return

    heat[nr][nc] += power
    dfs(nr, nc, d, power)


result = [-1]*M  # 최종 출력용
delete = [False] * M #거북이 삭제여부

# 메인 반복문
for turn in range(1, 101):

    heat = [[0]*N for _ in range(N)] # 열기
    
    #1. 거북이 이동
    for idx in range(M):

        if delete[idx]:
            continue

        tr, tc = turtle[idx]

        nxt = bfs(tr, tc)

        if nxt is None:
            continue

        r, c = nxt

        t_map[tr][tc] = -1
        t_map[r][c] = idx

        turtle[idx] = (r, c)

        if (r, c) == (er, ec):
            result[idx] = turn
            delete[idx] = True
            t_map[r][c] = -1


    #2. 화산 압력 증가
    for r, c, p in vol:
        presure[r][c] += 10

    #3. 화산분출 및 연쇄
    fire_p = [False] * K

    while True:
        changed = False

        for idx in range(K):

            # 이미 분출한 화산 제외
            if fire_p[idx]:
                continue

            r, c, p = vol[idx]

            if presure[r][c] + heat[r][c] >= p:

                # 분출 상태 기록
                fire_p[idx] = True
                changed = True

                # 화산 중심의 열기
                heat[r][c] += p

                # 4방향 열기 전파
                for d in range(4):
                    dfs(r, c, d, p)

        # 새로운 분출이 없으면 종료
        if not changed:
            break


    #4. 화석화
    for idx in range(len(turtle)):
        if not delete[idx]:
            tr, tc = turtle[idx]

            if heat[tr][tc] >= 20:
                result[idx] = -1
                delete[idx] = True
    
    #5. 환경 초기화
    for idx in range(K):

        if fire_p[idx]:
            r, c, p = vol[idx]
            presure[r][c] = 0
    
    if all(delete):
        break

for score in result:
    print(score)
