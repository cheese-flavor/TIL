'''
p명의 산타, n격자, r, c (현재: 1,1), M개의 턴
두 칸 사이 거리: (r1-r2)**2 + (c1-c2)**2

1. 루돌프 움직임 (한번)
- 가장 가까운 산타로 1칸 돌진 (게임에서 탈락x) / 상하좌우 8방향
- 2명이상 -> r, c가 큰 

2. 산타 움직임
- P번 산타까지 순서대로 움직임 (기절, 격자 밖 탈락은 움직임 X)
- 루돌프에게 가까워지게 1칸 / 다른 산타 있는 칸, 게임밖 x
- 안움직임: 가까워지는 방법이 아니면, 움직일 수 없으면 안 움직임
- 상우하좌 우선순위

3. 충돌
- 같은 칸에 있으면 충돌
- 루돌프 이동 -> 산타는 c만큼의 점수 획득 -> 루돌프 이동 방향으로 밀려남
- 산타 이동 -> 산타는 d만큼의 점수 획득 -> 자신이 이동 반대 방향으로 밀려남
  - 밀려난 위치가 게임판 밖이면 게임 탈락
  - 산타 존재 시 상호작용

4. 상호작용
- 연쇄적으로 한칸씩 밀려남 1칸씩

5. 기절
- 산타는 루돌프와 충돌 후 기절
- k번째 턴 -> (k+1)번째 턴까지 기절 (한타임 쉬기)
- 기절 산타는 움직임 x, 충돌, 상호작용은 가능
- 돌진대상으로 선정 가능

6. 게임 종료
- m번째 이후 종료, p명 탈락시 종료, 매턴 이후, 아직 탈락 x 산타에게 1점 추가
- 게임 끝나고 각 산타가 얻은 최종 점수 구하기
'''

N, M, P, C, D = map(int, input().split())
er, ec = map(int, input().split()) #루돌프 위치
er, ec = er-1, ec-1

santa = [[-1] * N for _ in range(N)]

info = [None] * P
score = [0] * P
alive = [True] * P
stun = [0] * P

for _ in range(P):
    n, r, c = map(int, input().split())
    n -= 1
    r -= 1
    c -= 1
    info[n] = (r, c)
    santa[r][c] = n

rdr = [-1, -1, -1, 0, 1, 1, 1, 0]
rdc = [-1, 0, 1, 1, 1, 0, -1, -1]
sdr = [-1, 0, 1, 0]
sdc = [0, 1, 0, -1]

def push(num, dr, dc, power):

    r, c = info[num]
    santa[r][c] = -1
    nr, nc = r+dr*power, c+dc*power

    if not (0 <= nr < N and 0 <= nc < N):
        info[num] = None
        alive[num] = False
        return

    if santa[nr][nc] != -1:
        push(santa[nr][nc], dr, dc, 1)

    santa[nr][nc] = num
    info[num] = (nr, nc)


for m in range(M):

    #1. 루돌프 이동 -> 충돌 
    # 가장 가까운 산타 찾기
    dist = float('inf')
    t = None

    for i in range(P):

        if not alive[i]:
            continue

        r, c = info[i]
        new_dist = (er-r)**2 + (ec-c)**2

        if dist > new_dist:
            dist = new_dist
            t = (r, c)

        elif dist == new_dist:
            if r > t[0]:
                t = (r, c)
            elif r == t[0] and c > t[1]:
                t = (r, c)

    # 루돌프 이동
    rr, rc = er, ec
    r_direction = 0

    for d in range(8):
        r, c = t
        nr, nc = er + rdr[d], ec + rdc[d]
        if 0 <= nr < N and 0 <= nc < N:
            new_dist = (nr-r)**2 + (nc-c)**2
            if dist > new_dist:
                dist = new_dist
                rr, rc = nr, nc
                r_direction = d
    #최신화
    er, ec = rr, rc

    #충돌 (def 처리 해야될 듯?)
    if santa[er][ec] != -1:
        num = santa[er][ec]

        score[num] += C
        stun[num] = m + 2

        push(num, rdr[r_direction], rdc[r_direction], C)


    #2. 산타 이동
    for num in range(P):

        if not alive[num] or m < stun[num]:
            continue

        r, c = info[num]
        dist = (er-r)**2 + (ec-c)**2
        sr, sc = r, c
        s_direction = -1

        for d in range(4):
            nr = r + sdr[d]
            nc = c + sdc[d]

            if 0 <= nr < N and 0 <= nc < N:
                if santa[nr][nc] == -1:
                    new_dist = (er-nr)**2 + (ec-nc)**2
                    if dist > new_dist:
                        dist = new_dist
                        sr, sc = nr, nc
                        s_direction = d

        if s_direction == -1:
            continue

        else:
            santa[r][c] = -1
            santa[sr][sc] = num
            info[num] = (sr, sc)

        # 충돌
        if (sr, sc) == (er, ec):
            score[num] += D
            stun[num] = m + 2
            push(num, -sdr[s_direction], -sdc[s_direction], D)

    #3. 종료조건
    if alive.count(False) >= P:
        break

    for i in range(len(alive)):
        if alive[i]:
            score[i] += 1

print(*score)