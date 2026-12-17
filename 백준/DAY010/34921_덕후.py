# 플랫폼: 백준
# 회차: DAY010
# 문제: 34921 덕후
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/34921
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 직접 풀이
# 시간복잡도: O(1) / 공간복잡도: O(1)

a, t = map(int, input().split())
if 10 + 2*(25-a+t) <= 0:
    print(0)
else:
    print(10 + 2*(25-a+t))
