'''
n 크기 격자, 빈격자, 초기 능력치

1라운드
1. 뱡향으로 한칸 / 없으면 방향 반대로
2-1. 이동방향 플레이어 x, 총이 있는지 확인
    - 총 없으면 총을 가짐
    - 총 있으면 더 큰걸로 교환
2-2. 이동방향 플레이어 O, 초기능력치와 공격력 합 비교
    - 값이 같으면 초기 능력치 높은 사람이 승리
    - 이긴 플레이어: 차이값만큼 포인트를 획득 / 승리칸에 가장 공격 높은거 챙기기
    - 진 플레이어: 총을 해당 격자에 두고, 방향으로 한칸 이동
                  이동칸에 다른 플레이어 0 or 격자 밖: 오른쪽 90도 회전 -> 빈칸으로 이동
                  이동칸에 총이 있다면: 공격력 높은 총 가지기

모든 플레이어가 다 진행하면 라운드 종료
k 라운드 진행 후 각 플레이어들의 포인트 전체 출력
'''

N, M, K = map(int, input().split())
guns = [[[g] for g in map(int, input().split())] for _ in range(N)]  # 총이 여러개라 이부분 수정 필요
players = [] # x, y, d 방향, s 초기 능력치
for _ in range(M):
    r, c, d, s = map(int, input().split())
    players.append([r-1, c-1, d, s])

p_guns = [0] * M  # 각 플레이어 총
total = [0] * M   # 최종점수판

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

loc = [] # 위치용 맵
for r, c, d, s in players:
    loc.append((r, c))

# 실제 시작
for _ in range(K):
    for p1 in range(M):
        r1, c1, d1, s1 = players[p1]

        #1. 한칸 이동
        if 0 <= r1 + dr[d1] < N and 0 <= c1 + dc[d1] < N:
            nr, nc = r1 + dr[d1], c1 + dc[d1]
        else:
            d1 = (d1 + 2) % 4
            nr, nc = r1 + (dr[d1]), c1 + (dc[d1])
        
        #2. 플레이어 유무

        # 플레이어 존재 시       
        if (nr, nc) in loc:
            p2 = loc.index((nr, nc))
            r2, c2, d2, s2 = players[p2]
            loc[p1] = (nr, nc)
            win = 0

            # 결투 시작 (승자 패자 선별)
            if s1 + p_guns[p1] > s2 + p_guns[p2]:
                win = p1

            elif s1 + p_guns[p1] < s2 + p_guns[p2]:
                win = p2

            else:
                if s1 > s2:
                    win = p1

                elif s1 < s2:
                    win = p2

            if win == p1:
                # 이동 플레이어 정보 최신화 및 포인트 추가
                players[p1] = [nr, nc, d1, s1]
                total[p1] += (s1 + p_guns[p1]) - (s2 + p_guns[p2])
                        
                # 총 최신화
                guns[nr][nc].append(p_guns[p2])
                p_guns[p2] = 0
                guns[nr][nc].sort(reverse= True)
                if p_guns[p1] < guns[nr][nc][0]:
                    p_guns[p1], guns[nr][nc][0] = guns[nr][nc][0], p_guns[p1]

                # 패배 최신화
                
                for d in range(4):
                    nd = (d2+d)%4
                    nr2, nc2 = r2 + dr[nd], c2 + dc[nd]
                    if 0 <= nr2 < N and 0 <= nc2 < N and (nr2, nc2) not in loc:
                        players[p2] = [nr2, nc2, nd, s2]
                        loc[p2] = (nr2, nc2)
                        guns[nr2][nc2].sort(reverse= True)
                        if guns[nr2][nc2][0] != 0:
                            p_guns[p2], guns[nr2][nc2][0] = guns[nr2][nc2][0], p_guns[p2]
                        break

            else:
                # 이동 플레이어 정보 최신화 및 포인트 추가
                total[p2] += (s2 + p_guns[p2]) - (s1 + p_guns[p1])
                        
                # 총 최신화
                guns[r2][c2].append(p_guns[p1])
                p_guns[p1] = 0
                guns[r2][c2].sort(reverse= True)
                if p_guns[p2] < guns[r2][c2][0]:
                    p_guns[p2], guns[r2][c2][0] = guns[r2][c2][0], p_guns[p2]
                
                for d in range(4):
                    nd = (d1+d)%4
                    nr1, nc1 = nr + dr[nd], nc + dc[nd]
                    if 0 <= nr1 < N and 0 <= nc1 < N and (nr1, nc1) not in loc:
                        players[p1] = [nr1, nc1, nd, s1]
                        loc[p1] = (nr1, nc1)
                        guns[nr1][nc1].sort(reverse= True)
                        if guns[nr1][nc1][0] != 0:
                            p_guns[p1], guns[nr1][nc1][0] = guns[nr1][nc1][0], p_guns[p1]
                        break

        
        # 플레이어가 존재안하면
        else:
            # 총 최신화
            guns[nr][nc].sort(reverse= True)
            if p_guns[p1] < guns[nr][nc][0]:
                p_guns[p1], guns[nr][nc][0] = guns[nr][nc][0], p_guns[p1]
            
            # 플레이어 정보 최신화
            players[p1] = [nr, nc, d1, s1]
            loc[p1] = (nr, nc)

# 출력                    
print(*total)
