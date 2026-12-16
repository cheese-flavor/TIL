# 플랫폼: 백준 (BOJ)
# 회차: DAY008
# 문제 번호: 14652
# 문제명: 나는 행복합니다~
# 난이도: Bronze V (학습 배정 기준)
# 링크: https://acmicpc.net/problem/14652
# 채점 결과: 정답 (사용자 확인, 제출 페이지 독립 검증 미실시)
# 시간복잡도: O(1)
# 공간복잡도: O(1)

n, m, k = map(int, input().split())

if k == 0:
    print(0, 0)
    
else:
    i, j = k // m, k % m
    print(i, j)
