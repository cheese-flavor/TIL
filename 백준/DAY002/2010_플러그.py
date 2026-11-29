# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 2010 - 플러그
# 난이도: Bronze III (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/2010
# 채점: 수정 후 정답 (사용자 확인)
# 시간복잡도: O(N)
# 공간복잡도: O(1)

import sys
input = sys.stdin.readline

n = int(input())
answer = 0
for _ in range(n):
    answer += int(input())
print(answer-(n-1))
