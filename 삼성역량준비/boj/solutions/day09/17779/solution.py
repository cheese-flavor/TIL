# 대화에서 공유한 코드에 정답 보고된 분류 교체안을 적용한 복원본
N = int(input())
A = [list(map(int, input().split())) for _ in range(N)]

answer = float('inf')

def divide(x, y, d1, d2):
    district = [[0]*N for _ in range(N)]

    # 1번, 4번 경계선
    for i in range(d1+1):
        district[x+i][y-i] = 5
        district[x+d2+i][y+d2-i] = 5

    # 2번, 3번 경계선
    for i in range(d2+1):
        district[x+i][y+i] = 5
        district[x+d1+i][y-d1+i] = 5

    # 경계선 내부 채우기
    for r in range(x, x+d1+d2+1):
        boundary = []

        for c in range(N):
            if district[r][c] == 5:
                boundary.append(c)

        left = boundary[0]
        right = boundary[-1]

        for f in range(left, right):
            district[r][f] = 5

    # 1번 선거구
    for r in range(x+d1):
        for c in range(y+1):
            if district[r][c] == 5:
                break
            district[r][c] = 1

    # 2번 선거구
    for r in range(x+d2+1):
        for c in range(N-1, y, -1):
            if district[r][c] == 5:
                break
            district[r][c] = 2

    # 3번 선거구
    for r in range(x+d1, N):
        for c in range(y-d1+d2):
            if district[r][c] == 5:
                break
            district[r][c] = 3

    # 4번 선거구
    for r in range(x+d2+1, N):
        for c in range(N-1, y-d1+d2-1, -1):
            if district[r][c] == 5:
                break
            district[r][c] = 4

    population = [0] * 5

    for r in range(N):
        for c in range(N):
            population[district[r][c]-1] += A[r][c]

    return max(population) - min(population)

for x in range(N):
    for y in range(N):
        for d1 in range(1, N):
            for d2 in range(1, N):
                if x+d1+d2 < N and y-d1 >= 0 and y+d2 < N:
                    result = divide(x, y, d1, d2)
                    answer = min(answer, result)

print(answer)
