from collections import deque

N, M = map(int, input().split())
sr, sc, er, ec = map(int, input().split())

arr = list(map(int, input().split()))
soldier = []

for i in range(0, len(arr), 2):
    soldier.append((arr[i], arr[i+1]))

vilage = [list(map(int, input().split())) for _ in range(N)]

# 상, 하, 좌, 우
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


# 1. 메두사의 전체 최단경로 계산
def move_m(sr, sc, er, ec):
    parent = [[None]*N for _ in range(N)]
    visited = [[False]*N for _ in range(N)]

    q = deque()
    q.append((sr, sc))
    visited[sr][sc] = True

    while q:
        r, c = q.popleft()

        # 도착 시 경로 복원
        if (r, c) == (er, ec):
            path = []

            while (r, c) != (sr, sc):
                path.append((r, c))
                r, c = parent[r][c]

            path.reverse()
            return path

        for d in range(4):
            nr, nc = r + dr[d], c + dc[d]

            if 0 <= nr < N and 0 <= nc < N:
                if not visited[nr][nc] and vilage[nr][nc] == 0:
                    visited[nr][nc] = True
                    q.append((nr, nc))
                    parent[nr][nc] = (r, c)

    return None


# 2. 특정 방향의 시야 및 석화 전사 수 계산
def make_sight(sr, sc, d, soldier_map):
    sight = [[False]*N for _ in range(N)]
    rock = 0

    # 현재 거리에서 가려진 상대좌표
    hidden = set()

    for i in range(1, N):
        next_hidden = set()

        for j in range(-i, i+1):

            # 상, 하
            if d == 0 or d == 1:
                nr = sr + dr[d]*i
                nc = sc + j

            # 좌, 우
            else:
                nr = sr + j
                nc = sc + dc[d]*i

            if not (0 <= nr < N and 0 <= nc < N):
                continue

            # 가려지지 않은 칸
            if j not in hidden:
                sight[nr][nc] = True
                rock += soldier_map[nr][nc]

            # 이미 가려진 칸 또는 전사가 있는 칸
            if j in hidden or soldier_map[nr][nc] > 0:

                # 뒤쪽 직선 방향 차단
                next_hidden.add(j)

                # 왼쪽 또는 위쪽 영역 차단
                if j < 0:
                    next_hidden.add(j-1)

                # 오른쪽 또는 아래쪽 영역 차단
                elif j > 0:
                    next_hidden.add(j+1)

        hidden = next_hidden

    return sight, rock


# 3. 메두사의 전체 경로 확인
path = move_m(sr, sc, er, ec)

if path is None:
    print(-1)

else:
    for sr, sc in path:

        soldier_rsum = 0
        rock = 0
        attack = 0

        # 공원 도착 시 종료
        if (sr, sc) == (er, ec):
            print(0)
            break

        # 1. 메두사가 이동한 칸의 전사 제거
        temp = []

        for pr, pc in soldier:
            if (pr, pc) != (sr, sc):
                temp.append((pr, pc))

        soldier = temp

        # 각 칸에 존재하는 전사 수 기록
        soldier_map = [[0]*N for _ in range(N)]

        for pr, pc in soldier:
            soldier_map[pr][pc] += 1

        # 2. 메두사 시선 선택
        max_rock = -1
        best_sight = None

        for d in range(4):
            sight, count = make_sight(sr, sc, d, soldier_map)

            if count > max_rock:
                max_rock = count
                best_sight = sight

        rock = max_rock

        # 3. 전사 이동
        temp = []

        for pr, pc in soldier:

            # 돌로 변한 전사는 이동하지 않음
            if best_sight[pr][pc]:
                temp.append((pr, pc))
                continue

            # 첫 번째, 두 번째 이동
            for step in range(2):

                # 메두사 도착 시 추가 이동 중단
                if (pr, pc) == (sr, sc):
                    break

                dist = abs(pr-sr) + abs(pc-sc)

                if step == 0:
                    directions = [0, 1, 2, 3]
                else:
                    directions = [2, 3, 0, 1]

                for d in directions:
                    nr = pr + dr[d]
                    nc = pc + dc[d]

                    if 0 <= nr < N and 0 <= nc < N:

                        new_dist = abs(nr-sr) + abs(nc-sc)

                        if new_dist < dist and not best_sight[nr][nc]:
                            pr, pc = nr, nc
                            soldier_rsum += 1
                            break

            # 4. 전사 공격
            if (pr, pc) == (sr, sc):
                attack += 1
            else:
                temp.append((pr, pc))

        soldier = temp

        # 5. 매 턴 결과 출력
        print(soldier_rsum, rock, attack)