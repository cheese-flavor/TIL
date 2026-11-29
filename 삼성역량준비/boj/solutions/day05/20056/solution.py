# BOJ 20056 마법사 상어와 파이어볼
# https://www.acmicpc.net/problem/20056
# 사용자 최종 공유본, BOJ 정답(사용자 보고), 실제 제출 원문 미대조
'''
nn 격자에 m개 발사 / 좌우열 연결되어있음
가장 처음에 파이어볼은 각자 위치에서 이동 대기
i번 위치 (ri, ci), 질량 mi, 속력 si, 방향 di
이동 K번 명령 후, 남아있는 파이어볼 질량의 합을 구하기

1. 자신의 방향 di로 속력 si칸 만큼 이동
    - 이동 중 같은 칸에 여러 개의 유
2. 이동 끝난 뒤, 2개 이상의 파이어볼이 있는 칸(여기서만 나뉘네)
    - 같은 칸에 하나로 합침
    - 파이어볼은 4개의 파이어볼로 나누어진다.
    - 나누어진 파이어볼의 질량, 속력, 방향
        - 질량 = ⌊(합쳐진 파이어볼 질량의 합)/5⌋
        - 속력 = ⌊(합쳐진 파이어볼 속력의 합)/(합쳐진 파이어볼의 개수)⌋
        - 합쳐지는 파이어볼의 방향이 모두 홀수이거나 모두 짝수이면, 
          0, 2, 4, 6이 되고, 그렇지 않으면 1, 3, 5, 7
    - 질량이 0인 파이어볼은 소멸
'''
# 초기 설정
N, M, K = map(int, input().split())
ball = []
for _ in range(M):
    r, c, m, s, d = map(int, input().split())
    ball.append([r-1, c-1, m, s, d])

'''
7	0	1
6	 	2
5	4	3
'''
dr = [-1, -1, 0, 1, 1, 1, 0, -1]
dc = [0, 1, 1, 1, 0, -1, -1, -1]
command = 0

while command < K:
    #0. 파악용 배열 생성
    count = [[[0] for _ in range(N)] for _ in range(N)] 
    fire = [[[0, 0, 0] for _ in range(N)] for _ in range(N)]
    
    #1. 파이어볼 이동
    for b in ball:
        r, c, m, s, d = b
        nr, nc = (r+dr[d]*s)%N, (c+dc[d]*s)%N
                
        # 파악용에 다 최신화
        fire[nr][nc][0] += m
        fire[nr][nc][1] += s
        fire[nr][nc][2] += d
        count[nr][nc][0] += 1
        count[nr][nc].append(d%2) 
        
    ball = [] #초기화
    
    #2. 2개이상 파이어볼 처리
    for r in range(N):
        for c in range(N):
            if count[r][c][0] == 1:
                m, s, d = fire[r][c]
                ball.append([r, c, m, s, d])
            
            elif count[r][c][0] >= 2: # 2개이상
                if fire[r][c][0] >= 5: #소멸 기준
                    nm = fire[r][c][0] // 5
                    ns = fire[r][c][1] // count[r][c][0]
                    
                    # 합쳐지는 방향 확인
                    possible = True
                    for i in range(2, len(count[r][c])):                        
                        if count[r][c][1] != count[r][c][i]:
                            possible = False
                            break
                    if possible:
                        for nd in range(0, 7, 2):
                            ball.append([r, c, nm, ns, nd])
                    else:
                        for nd in range(1, 8, 2):
                            ball.append([r, c, nm, ns, nd])

    command += 1
    
# 남아있는 질량
answer = 0
for b in ball:
    answer += b[2]  #분해된거니까 그냥 ball 기준으로만
print(answer)
