'''
n x n 격자, 각 칸 색깔 1 <=  <= 10 / 색깔별 그룹화
예술점수: (a칸수 + b칸수) * a값 * b값 * ab 맞닿은값 -> 조화값을 다 더함

초기 예술 점수 구한 뒤 회전 진행
십자모양: 반시계 90도 / 그외 사각형: 시계 90도

초기+1회+2회+3회 합한값 출력
'''

N = int(input())
picture = [list(map(int, input().split())) for _ in range(N)]

dr = [-1, 0, 1, 0]
dc = [0, -1, 0, 1]


def get_score():

    # 1. 그룹 정보 초기화
    group = [[0] * N for _ in range(N)]
    group_info = {}
    group_id = 0

    # 2. DFS 함수 정의
    def dfs(r, c, color, group_id):

        # 현재 칸 그룹 번호 부여
        group[r][c] = group_id

        count = 1

        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]

            # 탐색 조건 작성
            if 0 <= nr < N and 0 <= nc < N:
                if picture[nr][nc] == color and group[nr][nc] == 0:
                    count += dfs(nr, nc, color, group_id)

        return count

    # 3. 전체 그룹 생성
    for r in range(N):
        for c in range(N):

            if group[r][c] == 0:

                group_id += 1
                color = picture[r][c]

                count = dfs(r, c, color, group_id)

                group_info[group_id] = (color, count)

    # 4. 접촉면 계산
    contact = {}

    for r in range(N):
        for c in range(N):

            a = group[r][c]

            for d in [2, 3]:
                nr = r + dr[d]
                nc = c + dc[d]

                if 0 <= nr < N and 0 <= nc < N:

                    b = group[nr][nc]

                    if a != b:
                        # 그룹 조합 생성
                        key = (min(a, b), max(a, b))

                        # 접촉면 개수 누적
                        if key in contact:
                            contact[key] += 1
                    
                        else:
                            contact[key] = 1


    # 5. 예술 점수 계산
    score = 0

    for (a, b), edge_count in contact.items():

        a_color, a_count = group_info[a]
        b_color, b_count = group_info[b]

        score += (a_count + b_count) * a_color * b_color * edge_count

    return score

def rotate():

    mid = N // 2
    new_picture = [row[:] for row in picture]

    # 1. 십자 영역 반시계 회전
    for r in range(N):
        for c in range(N):

            if r == mid or c == mid:

                nr = N - 1 - c
                nc = r

                new_picture[nr][nc] = picture[r][c]

    # 2. 사각형 회전 함수
    def rotate_square(sr, sc):

        for r in range(mid):
            for c in range(mid):

                nr = c
                nc = mid - 1 - r

                new_picture[sr + nr][sc + nc] = picture[sr + r][sc + c]

    # 3. 네 개 사각형 회전
    rotate_square(0, 0)
    rotate_square(0, mid + 1)
    rotate_square(mid + 1, 0)
    rotate_square(mid + 1, mid + 1)

    # 4. 회전 결과 반영
    picture[:] = new_picture

answer = get_score()

for _ in range(3):
    rotate()
    answer += get_score()

print(answer)