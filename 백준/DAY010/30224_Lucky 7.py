# 플랫폼: 백준
# 회차: DAY010
# 문제: 30224 Lucky 7
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/30224
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드
# 시간복잡도: O(log N) / 공간복잡도: O(log N)

n = int(input())

contains = '7' in str(n)
divisible = n % 7 == 0

if contains and divisible:
    print(3)
elif contains:
    print(2)
elif divisible:
    print(1)
else:
    print(0)
