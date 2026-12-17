# 플랫폼: 백준
# 회차: DAY010
# 문제: 34454 Roller Coaster Ride
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/34454
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드
# 시간복잡도: O(1) / 공간복잡도: O(1)

n = int(input())
c = int(input())
p = int(input())

if n <= c * p:
    print('yes')
else:
    print('no')
