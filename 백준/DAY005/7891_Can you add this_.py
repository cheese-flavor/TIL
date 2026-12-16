# 플랫폼: 백준 (BOJ)
# 회차: DAY005
# 문제 번호: 7891
# 문제명: Can you add this?
# 난이도: Bronze V (기존 배정)
# 링크: https://acmicpc.net/problem/7891
# 채점 결과: 이전 학습 기록상 정답, 독립 검증 미실시
# 코드 출처: 사용자 제출 메시지
# 시간복잡도: O(N)
# 공간복잡도: O(1)

N = int(input())
for _ in range(N):
    n, m = map(int, input().split())
    print(n+m)
