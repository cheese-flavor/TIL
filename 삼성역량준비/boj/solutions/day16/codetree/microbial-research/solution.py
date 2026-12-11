'''
NN 격자, 0,0부터 / Q번의 실험

1. 미생물 투입
- 좌측하단(r1, c1), 우측하단(r2, c2) 직사각형 영역
- 새로 투입된 애들만 남김 (이전 애들 냠냠)
- 기존 미생물이 먹혀서 영역이 둘이상 나뉘면 해당 무리 모두 사라짐 (dfs로 ?)

2. 배양용기 이동 (모든 미생물을 새 용기로 옮김)
- 영역 넓은 무리 선택 -> 둘이상 먼저 투입된 애들 (리스트 순서로)
- 이동시 기존 용기 형태 유지, 범위 내 유지, 겹치지 않도록 -> x 작은 위치로, y 작은 위치로
- 공간이 없으면 해당 용기 삭제 

3. 실험결과 기록 (매번)
- 인접한(상하좌우) 영역끼리 곱한 결과 출력
'''

N, Q = map(int, input().split())
arr = [[-1]*N for _ in range(N)]

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

def dfs(r, c, group):
    visited[r][c] = True
    group.append((r, c))

    for d in range(4):
        nr, nc = r + dr[d], c + dc[d]

        if 0 <= nr < N and 0 <= nc < N:
            if not visited[nr][nc] and arr[nr][nc] == arr[r][c]:
                dfs(nr, nc, group)

for q in range(Q):
    r1, c1, r2, c2 = map(int, input().split())

    #1. 미생물 투입
    #배열 i로 추가
    for r in range(r1, r2):
        for c in range(c1, c2):
            arr[r][c] = q

    # 둘 이상으로 쪼개진 경우 / 쪼개겠다는걸 어떻게 파악하지?
    visited = [[False] * N for _ in range(N)]
    groups = {}
    dead = set()

    for r in range(N):
        for c in range(N):

            if arr[r][c] == -1 or visited[r][c]:
                continue

            num = arr[r][c]

            group = []
            dfs(r, c, group)

            if num in groups:
                dead.add(num)
            else:
                groups[num] = group

    # 분리된 미생물 제거
    for num in dead:
        del groups[num]


    #2. 용기 이동
    # 사이즈 기반으로 순서 정리
    order = list(groups.keys())
    order.sort(key=lambda x: (-len(groups[x]), x))

    new_arr = [[-1] * N for _ in range(N)]

    for num in order:

        group = groups[num]

        # 0값으로 초기화해서 형태만 만들 수 있도록
        min_r = min(r for r, c in group)
        min_c = min(c for r, c in group)

        shape = [(r-min_r, c-min_c) for r, c in group]

        found = False

        for r in range(N):
            for c in range(N):

                possible = True

                # 1. shape의 모든 좌표가 배치 가능한지 확인
                for sr, sc in shape:
                    nr, nc = r + sr, c + sc

                    if not (0 <= nr < N and 0 <= nc < N):
                        possible = False
                        break

                    if new_arr[nr][nc] != -1:
                        possible = False
                        break

                # 2. 배치 가능하다면 new_arr에 기록
                if possible:
                    for sr, sc in shape:
                        nr, nc = r + sr, c + sc
                        new_arr[nr][nc] = num

                    found = True
                    break
                    
                # 3. found = True 및 break
                if found:
                    break

            if found:
                break

    arr = new_arr
    
    #3. 실험결과 출력
    comb = set()

    #한칸이라도 만나면 인접 / 전체탐색은 비효율적일꺼 같긴한데 일단해보기
    for r in range(N):
        for c in range(N):

            if arr[r][c] != -1:
                for d in range(4):
                    nr, nc = r+dr[d], c+dc[d]

                    if 0 <= nr < N and 0 <= nc < N:
                        if arr[nr][nc] != -1 and arr[nr][nc] != arr[r][c]:
                            comb.add(tuple(sorted((arr[r][c], arr[nr][nc]))))


    result = 0

    for a, b in comb:
        result += len(groups[a]) * len(groups[b])

    print(result)
