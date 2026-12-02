# 공유 코드의 좌표 저장 순서를 수정한 복원본. 실제 제출 원문 미대조.
arr = [[0] * 101 for _ in range(101)]
dx = [1, 0, -1, 0]
dy = [0, -1, 0, 1]

def make_curve(d, g):
    directions = [d]

    for _ in range(g):
        for i in range(len(directions)-1, -1, -1):
            directions.append((directions[i]+1)%4)
    return directions

def draw_curve(x, y, directions):
    arr[y][x] = 1
    for d in directions:
        x += dx[d]
        y += dy[d]
        arr[y][x] = 1

def count_square():
    count = 0
    for r in range(100):
        for c in range(100):
            if arr[r][c] == 1 and arr[r+1][c] == 1 and arr[r][c+1] == 1 and arr[r+1][c+1] == 1:
                count += 1
    return count

N = int(input())
for _ in range(N):
    x, y, d, g = map(int, input().split())
    directions = make_curve(d, g)
    draw_curve(x, y, directions)
answer = count_square()
print(answer)
