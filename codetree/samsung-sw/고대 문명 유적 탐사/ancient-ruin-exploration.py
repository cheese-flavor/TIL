'''
55 격자, 유물조각 7가지 종류 (1~7)

1. 탐사 진행
- 3X3 격자 선택 -> 회전
- 90, 180, 270 중 하나의 각도만큼 회전
- 선택된 격자는 항상 회전
- 회전 목표: 유물 1차 획득가치 최대화 -> 회전한 각도가 작은 -> 열, 행이 작은

2. 유물 획득
2-1 1차획득
- 상하좌우로 인접한 같은 종류 연결 -> 동일 번호 3개이상이면 유물이 되고 사라짐
- 유물들을 사라지고 조각 정보에 따라 새로 생김

2-2 조각 생성
- 유적 벽면 순서대로 새로운 조각 생성 (열번호 작은 순 -> 행번호가 큰 순서) / for i (큰값부터) for j in (작은값부터)

2-3 연쇄 획득
- 새로운 유물 생성 후에도 3개이상 연결 가능 -> 계속 반복 진행

3. 탐사반복
- K번 턴에 걸쳐 진행 -> 중간에 없어서 종료시, 아무값 출력 안됨
'''

K, M = map(int, input().split())
ground = [list(map(int, input().split())) for _ in range(5)]
piece = list(map(int, input().split()))

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

# dfs로 상하좌우 유물 번호 같은지로 연결 return path / return False
# 조각생성 -> dfs 적용 (연쇄획득 적용)

# 3x3 격자 생성 -> 회전 후 초기 유물이 가장 큰지를 파악 -> 초기 회전 d와 중심값 확인 후 적용
# K-1번 지정된 중심으로 회전값 다시 도출 및 DFS 연쇄획득 적용
# 조기탈출: K-1번 동안 유물이 안나오면 그냥 종료
# 매 턴마다 answer += 유물값 추가


# 격자 회전 함수
def rotate(r, c, g):

    temp = [row[:] for row in g]

    for i in range(3):
        for j in range(3):

            # 90도 시계 방향 회전 좌표 적용
            temp[r+j][c+2-i] = g[r+i][c+j]

    return temp

# 유물 찾기
def dfs(r, c, g, visited, path):

    # 현재 위치 방문 처리
    visited[r][c] = True

    # path에 현재 좌표 추가
    path.append((r, c))

    # 상하좌우 탐색
    for d in range(4):
        nr, nc = r+dr[d], c+dc[d]
        
        # 경계 확인
        if 0 <= nr < 5 and 0 <= nc < 5:
            if not visited[nr][nc] and g[r][c] == g[nr][nc]:
                dfs(nr, nc, g, visited, path)

# 격자 내 리스트 3이상인지
def find(g):

    visited = [[False] * 5 for _ in range(5)]
    result = []

    for r in range(5):
        for c in range(5):

            # 1. 방문하지 않은 위치인지 확인
            if not visited[r][c]:
                path = []
                dfs(r, c, g, visited, path)


                if len(path) >= 3:
                    result.extend(path)

    return result

num = 0 # 생성조각용

# 메인 반복문 시작
for _ in range(K):

    best = 0
    best_ground = None

    # 최적 회전 후보 탐색
    for d in range(1, 4):
        for c in range(3):
            for r in range(3):

                temp = [row[:] for row in ground]

                # 1. d번 회전
                for _ in range(d):
                    temp = rotate(r, c, temp)

                # 2. 획득 가능한 유물 좌표 확인
                result = find(temp)

                # 3. 획득 가치 계산
                if len(result) > best:
                    best = len(result)
                    best_ground = temp # 여긴 격자 정보를 저장하기 위함

    # 획득 가능한 유물이 없다면 전체 종료
    if best == 0:
        break
    ground = best_ground # 그라운드 최신화

    # 유물제거
    score = 0

    while True:

        result = find(ground)

        # 1. 획득할 유물이 없다면 연쇄 획득 종료
        if len(result) == 0:
            break

        # 2. 이번 획득 가치 score에 누적
        score += len(result)

        # 3. 제거 대상 좌표의 값을 0으로 변경
        for r, c in result:
            ground[r][c] = 0

        # 4. 열 오름차순, 행 내림차순으로
        #    0인 위치에 새로운 조각 채우기
        
        for j in range(5):
            for i in range(4, -1, -1):
                if ground[i][j] == 0:
                    ground[i][j] = piece[num]
                    num = (num+1)%(len(piece))

    print(score, end=' ')

