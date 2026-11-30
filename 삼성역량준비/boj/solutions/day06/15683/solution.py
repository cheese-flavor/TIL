# BOJ 15683 감시
# https://www.acmicpc.net/problem/15683
# 정답: 사용자 보고 / 채팅 공유 코드

'''
1: 우측 (d=4) / 2: 좌우 (d=2) / 3: 상우(d=4) / 4: 상좌우(d=2) / 5: 상하좌우
0은 빈 칸, 6은 벽
사각지대 최소 크기 = 남은 0의 최소합
'''
# 초기 설정
n, m = map(int, input().split())
room = [list(map(int, input().split())) for _ in range(n)] #지도
dr = [0, -1, 0, 1]
dc = [1, 0, -1, 0]

directions = {
    1: [[0], [1], [2], [3]],
    2: [[0, 2], [1, 3]],
    3: [[0, 1], [1, 2], [2, 3], [3, 0]],
    4: [[0, 1, 2], [1, 2, 3], [2, 3, 0], [3, 0, 1]],
    5: [[0, 1, 2, 3]]
}

cctv = []

for r in range(n):
    for c in range(m):
        if 1 <= room[r][c] <= 5:
            cctv.append((r, c, room[r][c]))
            
answer = n * m

def mv(r, c, d, board):

    nr = r + dr[d]
    nc = c + dc[d]

    while 0 <= nr < n and 0 <= nc < m:

        # 벽을 만나면 종료
        if board[nr][nc] == 6:
            break

        # 빈 칸이면 감시 영역으로 변경
        elif board[nr][nc] == 0:
            board[nr][nc] = -1

        # 다음 칸으로 이동
        nr = nr + dr[d]
        nc = nc + dc[d]
        
def dfs(idx, board):
    global answer

    # 종료 조건
    if idx == len(cctv):
        count = 0
        for row in board:
            count += row.count(0)
        answer = min(answer, count)
        return

    # 현재 CCTV 정보
    r, c, cctv_type = cctv[idx]

    # CCTV가 선택할 수 있는 감시 방향
    for ds in directions[cctv_type]:

        # 격자 복제
        next_board = [row[:] for row in board]

        # 선택된 방향들에 대해 감시 처리
        for d in ds:
            mv(r, c, d, next_board)

        # 다음 CCTV 방향 결정
        dfs(idx+1, next_board)


dfs(0, room)
print(answer)
