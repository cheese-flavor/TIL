'''
모든 수하물 적재될때까지의 시뮬
NN 격자, (1,1) 시작 / 벽 0, 레일 1 아래, 2 왼, 3 위, 4 오른쪽 / 적재장소 9 (여러개 가능)
수하물 B개, 1번부터~ / 무게 W, t번째 (r, c)칸으로 투입

1. 수하물 이동
- 동시에 칸의 방향에 따라 한칸 이동
- 앞칸이 막힌 경우: 기존에 있으면 안움직임
- 둘이상 같은칸, 가장 무거운, 번호가 작은

2. 적재 및 파손
- 적재에 도착하면 벨트 위에서 사라지고, 턴 번호로 기록
- 남은 수하물 -> 1단계 3턴 연속 이동 불가면 -> 파손 (우선 상태만 바뀜)
- 중간에 이동하면 연속 횟수 초기화

3. 수하물 투입
- 투입 예정 턴, 이미 지난 경우, 자신의 투입칸에 올라가려함
- 투입칸에 이미 있으면 투입 x
- 둘이상 투입 시, 투입 예정턴 이른 하물만 투입
- 투입되지 못하면 다음턴에서 다시 도전
'''
from collections import deque

N = int(input())
arr = [list(map(int, input().split())) for _ in range(N)]
B = int(input())
pack = []
for _ in range(B):
    t, r, c, w = map(int, input().split())
    pack.append((t, r-1, c-1, w))

package = [[-1]*N for _ in range(N)]

dr, dc = [1, 0, -1, 0], [0, -1, 0, 1] #레일 -1값으로 진행
result = [0] * B # 파손의 경우 -1*해서 적재 턴
stuck = [0] * B       # 연속 이동 실패 횟수
broken = [False] * B  # 영구적인 파손 여부
inserted = [False] * B # 투입 완료 여부
turn, complete = 0, 0

def bfs(package, new_package, candidates, move):
    q = deque()

    # 최초 빈칸 탐색
    for r in range(N):
        for c in range(N):
            if package[r][c] == -1 and candidates[r][c]:
                q.append((r, c))

    while q:
        r, c = q.popleft()

        if not candidates[r][c]:
            continue

        candidates[r][c].sort(
            key=lambda x: (-pack[x[0]][3], x[0])
        )

        idx, sr, sc = candidates[r][c][0]

        new_package[sr][sc] = -1
        new_package[r][c] = idx

        move[idx] = True

        # 이동으로 인해 발생한 새로운 빈칸
        q.append((sr, sc))

    return new_package

while complete < B:
    turn += 1

    # 1. 수하물 이동
    new_package = [[-1]*N for _ in range(N)]
    move = [False]*B
    candidates = [[[] for _ in range(N)] for _ in range(N)]

    # 1-1. 이동 후보 수집
    for r in range(N):
        for c in range(N):
            idx = package[r][c]

            if idx == -1:
                continue

            new_package[r][c] = idx

            d = arr[r][c] - 1
            nr, nc = r + dr[d], c + dc[d]

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            if arr[nr][nc] == 0:
                continue

            candidates[nr][nc].append((idx, r, c))

    # 1-2. 빈칸부터 연쇄 이동 처리
    package = bfs(package, new_package, candidates, move)
    
    #2. 적재
    for r in range(N):
        for c in range(N):
            if arr[r][c] == 9:
                idx = package[r][c]

                if idx != -1:
                    result[idx] = turn
                    package[r][c] = -1
                    complete += 1

    #3. 파손처리
    for r in range(N):
        for c in range(N):
            idx = package[r][c]

            if idx == -1:
                continue

            if move[idx]:
                stuck[idx] = 0

            else:
                stuck[idx] += 1

                if stuck[idx] >= 3:
                    broken[idx] = True
    
    #4. 
    order = list(range(B))
    order.sort(key=lambda x: (pack[x][0], x))

    for idx in order:

        if inserted[idx]:
            continue

        t, r, c, w = pack[idx]

        if turn < t:
            break

        if package[r][c] != -1:
            continue

        package[r][c] = idx
        inserted[idx] = True

#출력
for idx in range(B):
    if broken[idx]:
        result[idx] *= -1

print(*result)
