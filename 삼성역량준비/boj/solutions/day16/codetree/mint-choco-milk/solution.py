'''
NN 격자, (1, 1) 시작
학생 초기-> T 민트, C 초코, M 우유 -> 다른 사람 영향에 따라 바뀜
초기 신앙심, i행 j열 신앙심은 B로 주어짐
이후 T일 동안 아침, 점심, 저녁 순서로 진행

1. 아침
- 모든 학생 신앙심 1추가

2. 점심
- 인접한 학생끼리 음식이 같으면 그룹 형성 (상하좌우 네방향)
- 그룹 내 대표자 한명 선정 = 신앙심 가장 큰 -> 열 -> 행이 작은 경우
- 대표자 신앙심 그룹원수 만큼 추가, 나머지 그룹원 1씩 감소

3. 저녁
- 순서: 단일음식 -> 이중조합 -> 삼중조합
- 그룹내: 대표자의 신앙심 높은순 -> 행 작은 -> 열 작은

- 전파자 = 신앙심 1만 남기고 나머지를 간절함으로 바꿔서 전파에 사용
           전파 방향은 B를 4로 나눈 나머지 (위 아래 왼 오)
           전파 방향 한칸씩, 격자 밖, 간절함 0이면 종료
           전파대상이 전파자와 신봉음식 같은경우 넘김

           신봉 음식 다른 경우 X(?), Y(전파 대상 신앙심) / x가 간절함인가?
           1) X > Y 면 강한 전파
           - 전파대상 신봉음식 변경, 신앙심 +1, 전파자 간절함 (Y+1)만큼 깎임
           - 간절함 0이 되면 전파 종료

           2) X <= Y면 약한 전파
           - 모든 기본 음식에 관심, 모두 합친 음식을 신봉
           - 전파자 간절함 0 -> 전파 멈춤 -> 대상의 신앙심 X만큼 증가

- 전파 당한 학생: 방어상태가 되어 당일 전파 X, 추가 전파는 가능

각 날 마다, 민트초코우유, 민트초코, 민트우유, 초코우유, 우유, 초코, 민트 순서로 신앙심 총합 출력
'''

N, T = map(int, input().split())
food = [list(input().strip()) for _ in range(N)]
believe = [list(map(int, input().split())) for _ in range(N)]

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

# 점심 - 그룹화  -> dfs인지 bfs인지
# 그룹 리스트 생성
# 그룹 대표 생성

def dfs(r, c, group):
    visited[r][c] = True
    group.append((r, c))
    
    for d in range(4):
        nr, nc = r + dr[d], c + dc[d]
        if 0 <= nr < N and 0 <= nc < N:
            if not visited[nr][nc] and food[nr][nc] == food[r][c]:
                dfs(nr, nc, group)

# 메인
for _ in range(T):
    #1. 아침  -> 어차피 대표자한테 1씩 줘야해서 빼야하니까 그냥 진행 안하는걸루
    '''
    for r in range(N):
        for c in range(N):
            believe[r][c] += 1
    '''
    
    #2. 점심
    # 동일 그룹 생성
    visited = [[False] *N for _ in range(N)]
    path = []

    for r in range(N):
        for c in range(N):
            if not visited[r][c]:
                group = []
                dfs(r, c, group)
                path.append(group)
    
    # 대표자 선출
    represent = []

    for group in path:
        candidate = []

        for r, c in group:
            candidate.append((-believe[r][c], r, c))

        candidate.sort()

        b, lr, lc = candidate[0]

        believe[lr][lc] += len(group)

        represent.append((
            len(food[lr][lc]),
            -believe[lr][lc],
            lr,
            lc
            ))

    #3. 저녁
    represent.sort()
    defense = [[False] * N for _ in range(N)]

    for kind, b, r, c in represent:

        if defense[r][c]:
            continue

        source = food[r][c]
        d = believe[r][c] % 4 # 전파 방향 결정        
        X = believe[r][c] - 1 # 간절함 계산
        believe[r][c] = 1 # 전파자 신앙심 갱신

        # 4. while문을 통한 전파
        nr, nc = r, c

        while X > 0:

            nr += dr[d]
            nc += dc[d]

            if not (0 <= nr < N and 0 <= nc < N):
                break

            if source == food[nr][nc]:
                continue
            
            defense[nr][nc] = True
            Y = believe[nr][nc]

            if X > Y:
                food[nr][nc] = source
                believe[nr][nc] += 1
                X -= Y + 1

            else:
                food[nr][nc] = ''.join(sorted(set(food[nr][nc] + source)))
                believe[nr][nc] += X
                X = 0

    order = ['CMT', 'CT', 'MT', 'CM', 'M', 'C', 'T']
    result = [0] * 7

    for r in range(N):
        for c in range(N):
            for i in range(len(order)):
                if food[r][c] == order[i]:
                    result[i] += believe[r][c]

    print(*result)
