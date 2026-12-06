'''
m명, n격자, 좌상단 1,1
미로 3가지 상태
1. 빈칸: 이동가능한 칸
2. 벽: 이동 불가, 1~9이하 내구도, 회전할대 1씩 깎임, 0이되면 빈칸이 됨
3. 출구: 해당 칸 도달 -> 즉시 탈출

1. 사람 이동
- 두 위치의 최단거리로 정의됨 / 동시에 움직임 / 상하좌우
- 출구까지의 최단거리로
- 2개 이상 -> 상하로 움직이기 우선
- 못 움직이면 못 움직이기 / 한칸에 두명 이상 x

2. 미로 회전
- 한 명 이상 참가자 / 출구를 포함한 가장 작은 정사각형
- 가장 작은 크기를 갖는 정사각형이 2개 이상  -> r 작은거 -> c작은것
- 시계방향 90도 회전 -> 회전 벽의 내구도는 1씩 깎임

k초 동안 과정 반복 -> 그전에 다 탈출하면 끝
모든 참가자들의 이동거리 합과 출구 좌표 출력
'''
N, M, K = map(int, input().split())
game = [list(map(int, input().split())) for _ in range(N)]
player = []
for _ in range(M):
    r, c = map(int, input().split())
    player.append((r-1, c-1))
er, ec = map(int, input().split())
er, ec = er -1 , ec -1
answer = 0 #최종 칸수 합
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

for turn in range(K):

    # 1. 참가자 이동
    for i in range(len(player)):
        r, c = player[i]

        # 현재 출구까지의 거리
        dist = abs(r-er) + abs(c-ec)

        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]

            if 0 <= nr < N and 0 <= nc < N and game[nr][nc] == 0:
                new_dist = abs(nr-er) + abs(nc-ec)

                if dist > new_dist:
                    player[i] = (nr, nc)
                    answer += 1
                    break

    # 2. 탈출 참가자 제거
    temp = []

    for r, c in player:
        if (r, c) != (er, ec):
            temp.append((r, c))
    player = temp

    if not player:
        break

    #3. 정사각형
    # 3. 최소 정사각형 탐색
    found = False

    for size in range(2, N+1):
        for sr in range(N-size+1):
            for sc in range(N-size+1):

                # 출구 포함 여부 확인
                if sr <= er < sr+size and sc <= ec < sc+size:

                    # 참가자 포함 여부 확인
                    for r, c in player:
                        if sr <= r < sr+size and sc <= c < sc+size:
                            found = True
                            break

                if found:
                    break

            if found:
                break

        if found:
            break
    
    # 4. 정사각형 회전
    temp = [[0] * size for _ in range(size)]

    for i in range(size):
        for j in range(size):

            # 기존 격자의 값 가져오기
            value = game[sr+i][sc+j]

            # 벽이라면 내구도 1 감소
            if value > 0:
                value -= 1

            # 회전된 위치에 저장
            temp[j][size-1-i] = value

    # 회전 결과를 기존 격자에 반영
    for i in range(size):
        for j in range(size):
            game[sr+i][sc+j] = temp[i][j]


    # 5. 참가자 좌표 회전
    for idx in range(len(player)):
        r, c = player[idx]

        if sr <= r < sr+size and sc <= c < sc+size:

            # 내부 좌표 변환
            i = r - sr
            j = c - sc

            # 90도 회전
            ni = j
            nj = size - 1 - i

            # 전체 좌표 변환
            nr = ni + sr
            nc = nj + sc

            player[idx] = (nr, nc)

    # 6. 출구 좌표 회전 (참가자 반복문 밖)
    i = er - sr
    j = ec - sc

    # 90도 회전
    ni = j
    nj = size - 1 - i

    # 전체 좌표 변환 및 출구 위치 갱신
    er, ec = ni + sr, nj + sc

print(answer)
print(er+1, ec+1)
        