# BOJ 17144 미세먼지 안녕!
# https://www.acmicpc.net/problem/17144
# 마지막 채팅 공유본. 사용자 부분 수정 후 정답 보고, 실제 제출 원문 미대조.
'''
공기청정기 항상 1번열, 크기 두행
1초 동안 수행되는 내용 / 미세먼지 총량
1. 미세먼지 확산(미세먼지 있는 모든 칸에서 동시에)
    - (r, c)에 있는 미세먼지는 인접한 네 방향으로 확산
    - 인접방향에 공기청정기가 있거나, 칸이 없으면 확산 x
    - 확산되는 양은 A[r,c]/5 (소수점 버림)
    - (r, c)에 남은 양 = A[r,c] - ⌊A[r,c]/5⌋×(확산된 방향 개수)
    
2. 공기청정기 작동
    - 위쪽 청정기 = 반시계방향 순환, 아래쪽 청정기 = 시계방향 순환
    - 바람이 불면 미세먼지가 바람의 방향대로 한 칸씩 이동
    -  공기청정기로 들어간 미세먼지는 모두 정화됨
'''
# 초기 설정
R, C, T = map(int, input().split())
room = [list(map(int, input().split())) for _ in range(R)]
time = 0
dr = [-1, 0, 1, 0]
dc = [0, -1, 0, 1]
upper_d = [3, 0, 1, 2]
lower_d = [3, 2, 1, 0]
air = []
for r in range(R):
    if room[r][0] == -1:
        air.append((r, 0))
        
# 최적화 - 갈 수 있는 방향을 미리 지정    
neighbors = [[[] for _ in range(C)] for _ in range(R)]

for r in range(R):
    for c in range(C):
        if room[r][c] == -1:
            continue

        for d in range(4):
            nr, nc = r+dr[d], c+dc[d]

            if (0 <= nr < R and 0 <= nc < C
                and room[nr][nc] != -1):

                neighbors[r][c].append((nr, nc))
                
        
def circulate(r, c, directions, min_r, max_r):
    prev = 0
    d = 0

    while True:
        nr = r + dr[directions[d]]
        nc = c + dc[directions[d]]

        if min_r <= nr <= max_r and 0 <= nc < C:
            if room[nr][nc] == -1: # 공기청정기 위치에 도달시 종료
                break
            else:
                room[nr][nc], prev = prev, room[nr][nc]
                r, c = nr, nc
                
        else:
            d += 1  #방향 바꾸기
            continue

while time < T:
    #0. 확산용 배열 생성 -> 이후에 룸 배열로 병합
    arr = [[0]*C for _ in range(R)]
    
    #1. 미세먼지 확산
    for r in range(R):
        for c in range(C):
            if room[r][c] >= 5:
                v = room[r][c] // 5

                for nr, nc in neighbors[r][c]:
                    arr[nr][nc] += v

                arr[r][c] += room[r][c] - len(neighbors[r][c])*v

            else:
                arr[r][c] += room[r][c]
          
    room = arr #최신화
    
    #2. 공기청정기 작동
    circulate(air[0][0], 0, upper_d, 0, air[0][0])  # 위쪽청정기
    circulate(air[1][0], 0, lower_d, air[1][0], R-1) #아래쪽청정기

    time += 1

virus = 0
for i in range(R):
    virus += sum(room[i])
print(virus+2)
