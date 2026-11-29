# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 2475 - 검증수
# 난이도: Bronze V (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/2475
# 채점: 정답 (사용자 확인)
# 시간복잡도: O(1) (5개 고정)
# 공간복잡도: O(1) (5개 고정)

num = list(map(int, input().split()))
answer = 0
for n in num:
    answer += n**2
print(answer%10)
