# 대화 기반 복원본. 실제 정답 제출 원문 미확보, 독립 실행 미수행.
N, M, H = map(int, input().split())
arr = [[0] * (N-1) for _ in range(H)]
for _ in range(M):
    a, b = map(int, input().split())
    arr[a-1][b-1] = -1

def can_place(r, c):
    if arr[r][c] == -1:
        return False
    if 0 <= c-1 and arr[r][c-1] == -1:
        return False
    if c+1 < N-1 and arr[r][c+1] == -1:
        return False
    return True

def check(limit):
    wrong = 0
    for i in range(N):
        pos = i
        for r in range(H):
            if 0 <= pos-1 and arr[r][pos-1] == -1:
                pos -= 1
            elif pos < N-1 and arr[r][pos] == -1:
                pos += 1
        if i != pos:
            wrong += 1
            if wrong > limit:
                return wrong
    return wrong

answer = 4
max_count = 2 if M % 2 == 0 else 3

def dfs(r, c, count):
    global answer
    if count >= answer:
        return
    remain = max_count - count
    wrong = check(remain * 2)
    if wrong == 0:
        answer = min(answer, count)
        return
    if wrong > remain * 2:
        return
    if count == max_count:
        return
    for i in range(r, H):
        if i == r:
            start = c+1
        else:
            start = 0
        for j in range(start, N-1):
            if can_place(i, j):
                arr[i][j] = -1
                dfs(i, j, count+1)
                arr[i][j] = 0

dfs(0, -1, 0)
if answer == 4:
    print(-1)
else:
    print(answer)
