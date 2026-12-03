'''
N×M인 지도 / 지도의 오른쪽은 동쪽, 위쪽은 북쪽 (좌표값 입력받을때 -1 하기)
주사위의 각 면에는 1보다 크거나 같고, 6보다 작거나 같은 정수가 하나
주사위 한 면의 크기 = 지도 한 칸의 크기
  2
4 1 3
  5
  6

주사위 윗 면이 1이고, 동쪽 방향 3인 상태 좌표는 (1, 1) 이다.
지도의 각 칸에도 정수가 하나씩 있다. 
가장 처음에 주사위의 이동 방향은 동쪽이다. 
주사위의 이동 한 번은 다음과 같은 방식으로 이루어진다.

주사위가 이동 방향으로 한 칸 굴러간다. 
만약, 이동 방향에 칸이 없다면, 이동 방향을 반대로 한 다음 한 칸 굴러간다.
주사위가 도착한 칸 (x, y)에 대한 점수를 획득한다.
주사위의 아랫면에 있는 정수 A와 주사위가 있는 칸 (x, y)에 있는 
정수 B를 비교해 이동 방향을 결정한다.
A > B인 경우 이동 방향을 90도 시계 방향으로 회전시킨다.
A < B인 경우 이동 방향을 90도 반시계 방향으로 회전시킨다.
A = B인 경우 이동 방향에 변화는 없다.
칸 (x, y)에 대한 점수는 다음과 같이 구할 수 있다. (x, y)에 있는 정수를 B라고 했을때, (x, y)에서 동서남북 방향으로 연속해서 이동할 수 있는 칸의 수 C를 모두 구한다. 이때 이동할 수 있는 칸에는 모두 정수 B가 있어야 한다. 여기서 점수는 B와 C를 곱한 값이다.

보드의 크기와 각 칸에 있는 정수, 주사위의 이동 횟수 K가 주어졌을때, 
각 이동에서 획득하는 점수의 합을 구해보자.
 
예제 8은 같은 지도에서 이동하는 횟수를 매우 크게 (-> 최적화 하셈)
'''
from collections import deque

N, M, K = map(int, input().split())
board = [list(map(int, input().split())) for _ in range(N)]

# 이동 방향 (시계방향으로)
dr = [0, 1, 0, -1]
dc = [1, 0, -1, 0]

# 주사위 방향
dice_r = [6, 3, 1, 4]
dice_c = [6, 2, 1, 5]

r, c = 0, 0
d = 0
answer = 0

score = [[0]*M for _ in range(N)]
visited = [[False]*M for _ in range(N)]

def bfs(r, c):
    q = deque()
    cells = []
    B = board[r][c]
    
    q.append((r, c))
    cells.append((r, c))
    visited[r][c] = True

    # 시작 위치 설정
    while q:
        r, c = q.popleft()
        
        for d in range(4):
            nr, nc = r+dr[d], c+dc[d]
            
            if 0 <= nr < N and 0 <= nc < M:
                if board[nr][nc] == B and not visited[nr][nc]:
                    visited[nr][nc] = True
                    q.append((nr, nc))
                    cells.append((nr, nc))
                    
    for i, j in cells:
        score[i][j] = B*len(cells)

# 사전 스코어 업데이트
for r in range(N):
    for c in range(M):
        if not visited[r][c]:
            bfs(r, c)
            
# 주사위 기반
def roll(d):
    # 동쪽
    if d == 0:
        dice_r.append(dice_r.pop(0))
        dice_c[0], dice_c[2] = dice_r[0], dice_r[2]
        
    # 남쪽
    elif d == 1:
        dice_c.insert(0, dice_c.pop())
        dice_r[0], dice_r[2] = dice_c[0], dice_c[2]
        
    # 서쪽
    elif d == 2:
        dice_r.insert(0, dice_r.pop())
        dice_c[0], dice_c[2] = dice_r[0], dice_r[2]

    # 북쪽
    elif d == 3:
        dice_c.append(dice_c.pop(0))
        dice_r[0], dice_r[2] = dice_c[0], dice_c[2]

r, c = 0, 0
d = 0
answer = 0

for _ in range(K):
    # 1. 다음 이동 좌표 계산
    nr, nc = r+dr[d], c+dc[d] # -> 방향에 맞춰서

    # 2. 범위 확인 및 방향 반전
    if not (0 <= nr < N and 0 <= nc < M):
        d = (d+2) % 4
        nr, nc = r+dr[d], c+dc[d]

    r, c = nr, nc # 3. 위치 갱신
    roll(d) # 4. 주사위 회전
    answer += score[r][c] # 5. 점수 획득

    A = dice_r[0] # 6. 다음 이동 방향 결정
    B = board[r][c]
    
    if A > B:
        d = (d + 1) % 4
    elif A < B:
        d = (d - 1) % 4
    
print(answer)
