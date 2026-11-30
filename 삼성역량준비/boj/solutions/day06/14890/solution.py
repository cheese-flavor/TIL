# BOJ 14890 경사로
# https://www.acmicpc.net/problem/14890
# 정답: 사용자 보고 / 채팅 공유 코드 원본

N, L = map(int, input().split())
road = [list(map(int, input().split())) for _ in range(N)]
count = 0

#def로 r,c를 바꿔서 진행할 수 있으면 최적화 될 듯
def check(line):
    possible = True
    ud = [0] * N

    for i in range(N-1):

        if line[i] == line[i+1]:
            continue

        elif abs(line[i] - line[i+1]) >= 2:
            possible = False
            break

        else:
            # 내리막
            if line[i] - line[i+1] == 1:

                l_possible = True

                for j in range(1, L+1):
                    idx = i+j

                    if 0 <= idx < N and line[i+1] == line[idx] and ud[idx] == 0:
                        ud[idx] = -1
                    else:
                        l_possible = False
                        break

                if not l_possible:
                    possible = False
                    break

            # 오르막
            else:
                l_possible = True

                for j in range(L):
                    idx = i-j

                    if 0 <= idx < N and line[i] == line[idx] and ud[idx] == 0:
                        ud[idx] = 1
                    else:
                        l_possible = False
                        break

                if not l_possible:
                    possible = False
                    break

    return possible
                
# 가로
for r in range(N):
    line = road[r]
    if check(line):
        count += 1

# 세로
for c in range(N):
    line = [road[r][c] for r in range(N)]
    if check(line):
        count += 1            

print(count)
