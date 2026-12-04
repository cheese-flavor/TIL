'''
n * n 격자에 나무 수 / 벽의 정보
제초제의 경우 k의 범위만큼 대각선으로 퍼짐 / 벽이 있는 경우 가로막혀서 전파 X

매년 동안의 작업
1. 성장: 4방향 인접한 나무 존재만큼 +1
2. 번식: 인접한 빈칸 -> 번식 가능 개수만큼 나누어서 번식
3. 제초: 대각선 방향 많이 없어지는 칸에 진행 -> C년동안 제초제 남아있음
'''

N, M, K, C = map(int, input().split()) # m=박멸 진행년수, k = 제초제 확산 범위, c = 제초제 년수
tree = [list(map(int, input().split())) for _ in range(N)]

# 번식용
tree_dr = [-1, 0, 1, 0]
tree_dc = [0, -1, 0, 1]

# 제초
del_dr = [-1, -1, 1, 1]
del_dc = [-1, 1, 1, -1]

# 제초년수용 배열
delete = [[0]*N for _ in range(N)]

# 제초용 dfs -> 한뱡향으로만
# def dfs(start, ) 우선 그냥 for문으로 구현해보기
answer = 0 # 최종 없엔 나무 수 
year = 0
while year < M:

    #0. 제초년수 줄이기
    for r in range(N):
        for c in range(N):
            if delete[r][c] > 0:
                delete[r][c] -= 1

    #1. 성장과 번식
    # -1 벽, 0은 빈칸

    new_tree = [row[:] for row in tree] #번식 체크용

    for r in range(N):
        for c in range(N):
            if tree[r][c] > 0:

                # 성장
                g_count = 0
                z_count = 0
                for d in range(4):
                    nr, nc = r + tree_dr[d], c + tree_dc[d]
                    if 0 <= nr < N and 0 <= nc < N and delete[nr][nc] == 0:
                        if tree[nr][nc] > 0:
                            g_count += 1
                        elif tree[nr][nc] == 0:
                            z_count += 1

                new_tree[r][c] += g_count

                # 번식
                if z_count > 0:

                    t_grow = new_tree[r][c] // z_count

                    for d in range(4):
                        nr, nc = r + tree_dr[d], c + tree_dc[d]
                        if 0 <= nr < N and 0 <= nc < N and tree[nr][nc] == 0 and delete[nr][nc] == 0:
                            new_tree[nr][nc] += t_grow

    tree = new_tree
    total, total_list = 0, []

    #3. 제초
    for r in range(N):
        for c in range(N):
            if tree[r][c] > 0:
                max_count = tree[r][c]    # 제초 나무수
                semi_list = [(r, c)] # 삭제 리스트

                for d in range(4):
                    for i in range(1, K+1): #해당칸 포함
                        nr, nc = r + del_dr[d]*i, c + del_dc[d] *i

                        if 0 <= nr < N and 0 <= nc < N:
                            if tree[nr][nc] > 0:
                                max_count += tree[nr][nc]
                                semi_list.append((nr, nc))

                            elif tree[nr][nc] == 0:
                                semi_list.append((nr, nc)) # 0까지는 리스트 추가만 함
                                break

                            else:
                                break

                if total < max_count:
                    total = max_count
                    total_list = semi_list
    
    for r, c in total_list:
        tree[r][c] = 0
        delete[r][c] = C+1

    year += 1
    answer += total

print(answer)


