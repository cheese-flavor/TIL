N, M, K = map(int, input().split())

give = [list(map(int, input().split())) for _ in range(N)]
age = [list(map(int, input().split())) for _ in range(M)]

# (나이, 나무 개수) 형태로 저장
tree = [[[] for _ in range(N)] for _ in range(N)]

for t in age:
    r, c, a = t
    tree[r-1][c-1].append((a, 1))

grow = [[5]*N for _ in range(N)]

dr = [-1, -1, -1, 0, 1, 1, 1, 0]
dc = [-1, 0, 1, 1, 1, 0, -1, -1]

for _ in range(K):

    baby = [[0]*N for _ in range(N)]

    # 봄, 여름 및 가을 번식 수 계산
    for r in range(N):
        for c in range(N):
            new = []
            dead = 0
            breed = 0
            nutrient = grow[r][c]

            for a, cnt in tree[r][c]:

                # 생존 및 사망 나무 수 계산
                alive = min(cnt, nutrient // a)
                dead_cnt = cnt - alive

                # 봄: 생존한 나무 처리
                if alive > 0:
                    nutrient -= a * alive
                    new.append((a+1, alive))

                    # 가을 번식 수 계산
                    if (a+1) % 5 == 0:
                        breed += alive

                # 여름: 죽은 나무의 양분 계산
                dead += (a // 2) * dead_cnt

            # 가을: 인접 격자에 번식 수 누적
            if breed > 0:
                for d in range(8):
                    nr, nc = r+dr[d], c+dc[d]

                    if 0 <= nr < N and 0 <= nc < N:
                        baby[nr][nc] += breed

            # 나무 및 양분 최신화
            tree[r][c] = new
            grow[r][c] = nutrient + dead

    total = 0

    for r in range(N):
        for c in range(N):

            # 가을: 새로운 나무 추가
            if baby[r][c] > 0:
                tree[r][c] = [(1, baby[r][c])] + tree[r][c]

            # 겨울: 양분 추가
            grow[r][c] += give[r][c]

            # 전체 나무 수 계산
            for a, cnt in tree[r][c]:
                total += cnt

    if total == 0:
        break

print(total)
