'''
L 격자, 상단(1, 1), 빈칸 0 , 함정 1, 벽 2 / 격자 내에서만 진행
왕실의 기사 마력: r, c 위치에 h, w 너비의 직사각형 형태 , k 체력

1. 기사 이동: 명령 -> 상하좌우 한칸 이동 
- 이동하는 곳에 기사 존재 시, 기사도 한칸씩 이동
- 이동방향 끝에 벽 존재 시, 모든 기사 이동 불가
- 체스판에서 사라진 기사에서 명령 -> 아무 반응 x

2. 대결 데미지: 다른 기사를 밀치면 피해
- w, h 직사각형 내 함정수 만큼 피해를 입음 (밀쳐진 기사의 wh 기준)
- 현재 체력 이상이면 체스판에서 out
- 명령받은 기사는 x, 모두 밀린 이후에 데미지 입음
- 함정 없으면 피해 x

Q번에 걸쳐 왕의 명령이 주어지면 -> 생존 기사 데미지 합
'''

L, N, Q = map(int, input().split())

board = [list(map(int, input().split())) for _ in range(L)]
knight = [[-1] * L for _ in range(L)]
info = []
life = []

for i in range(N):
    r, c, h, w, k = map(int, input().split())
    r -= 1
    c -= 1

    info.append([r, c, h, w])
    life.append(k)

    for x in range(r, r + h):
        for y in range(c, c + w):
            knight[x][y] = i

initial_life = life[:]

command = []
for _ in range(Q):
    num, d = map(int, input().split())
    command.append((num-1, d))

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]


# def로 하나씩 이동 -> 갈 수 있는지 없는지만 확인 
def dfs(num, d, visited): 
    visited.add(num)
    r, c, h, w = info[num]
    nr = r + dr[d]
    nc = c + dc[d]

    for x in range(nr, nr + h):
        for y in range(nc, nc + w):
            if not (0 <= x < L and 0 <= y < L):
                return False

            if board[x][y] == 2:
                return False
            
            other = knight[x][y]
            if  other != -1 and other != num and other not in visited:
                if not dfs(other, d, visited):
                    return False

    return True


for num, d in command:

    if life[num] <= 0:
        continue

    visited = set()

    if dfs(num, d, visited):
        # 실제 기사 이동
        for other in visited:

            # 기존껄 -1로 바꿀까?
            r, c, h, w = info[other]
            for x in range(r, r + h):
                for y in range(c, c + w):
                    if knight[x][y] == other:
                        knight[x][y] = -1
            
            nr, nc = r + dr[d], c + dc[d]

            for x in range(nr, nr + h):
                for y in range(nc, nc + w):
                    knight[x][y] = other

                    # 데미지 계산
                    if other != num and board[x][y] == 1:
                        life[other] -= 1

            info[other] = [nr, nc, h, w]

    # 생명 <= 0 -> 해당 번호 다 삭제

        for other in visited:
            if life[other] <= 0:
                r, c, h, w = info[other]

            # 해당 기사의 격자 영역만 -1로 변경
                for x in range(r, r+h):
                    for y in range(c, c+w):
                        knight[x][y] = -1

answer = 0
for i in range(len(life)):
    if life[i] > 0:
        answer += ( initial_life[i] - life[i])
        
print(answer)