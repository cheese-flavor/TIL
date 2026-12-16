# 플랫폼: 백준
# 회차: DAY009
# 문제: 23235 The Fastest Sorting Algorithm In The World
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/23235
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 다국어 AI 제공 코드
# 시간 / 공간 복잡도: O(전체 입력 원소 수) / O(최대 케이스 길이)

count = 1

while True:
    arr = list(map(int, input().split()))

    if arr[0] == 0:
        break

    print(f'Case {count}: Sorting... done!')
    count += 1
