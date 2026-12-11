'''
NN 격자 (1, 1)부터 인듯?

1. 택배투입
- 택배: c(열), w(가로 크기), h(세로 크기), k(번호)
- 바닥으로 떨어짐(바닥에 닿거나, 내려가던 중 다른 짐을 만나면 멈춤)

2. 택배하차
- 왼쪽: 하차가능한 애들 선정, 번호가 작은거 한개
- 아래로 다시 정리
- 오른쪽: 동일
- 아래로 다시 정리

공간에 있는 택배 다 빠질때까지 반복
하차되는 순서를 한줄씩 프린트
'''

N, M = map(int, input().split())
space = [[0]*N for _ in range(N)]
box = []

def drop(r, c, h, w):
    while r + h < N:

        possible = True

        for j in range(c, c+w):
            if space[r+h][j] != 0:
                possible = False
                break

        if not possible:
            break

        r += 1

    return r

#1. 택배 투입
for _ in range(M):
    k, h, w, c = map(int, input().split()) # k(번호), h(세로 크기), w(가로 크기), c(열)
    c -= 1

    r = drop(0, c, h, w)
    
    for br in range(r, r+h):
        for bc in range(c, c+w):
            space[br][bc] = k
    
    box.append((k, r, c, h, w))


#2. 택배하차
direction = 0  # 0: 왼쪽, 1: 오른쪽

while box:

    # 1. 현재 방향으로 하차 가능한 택배 찾기
    candidate = []

    for k, r, c, h, w in box:

        possible = True
        
        if direction == 0:
            cols = range(c)
        else:
            cols = range(c+w, N)

        for i in range(r, r+h):
            for j in cols:

                if space[i][j] != 0:
                    possible = False
                    break

            if not possible:
                break

        if possible:
            candidate.append((k, r, c, h, w))

    # 2. 번호가 가장 작은 택배 선택
    target = min(candidate, key=lambda x: x[0])
    k, r, c, h, w = target
    box.remove(target)

    # 3. 택배 제거 및 출력
    for i in range(r, r+h):
        for j in range(c, c+w):
            space[i][j] = 0

    print(k)

    # 4. 아래쪽 택배부터 중력 적용
    box.sort(key=lambda x: -(x[1] + x[3]))
    
    for idx in range(len(box)):
        k, r, c, h, w = box[idx]

        # 1. 기존 택배 영역 0으로 변경
        for i in range(r, r+h):
            for j in range(c, c+w):
                space[i][j] = 0

        # 2. drop()으로 새로운 위치 계산
        r = drop(r, c, h, w)

        # 3. 새로운 택배 영역에 k값 기록
        for i in range(r, r+h):
            for j in range(c, c+w):
                space[i][j] = k

        # 4. 택배 정보 갱신
        box[idx] = (k, r, c, h, w)

    # 5. 방향 변경
    direction = 1 - direction
