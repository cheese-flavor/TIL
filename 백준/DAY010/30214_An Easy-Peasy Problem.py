# 플랫폼: 백준
# 회차: DAY010
# 문제: 30214 An Easy-Peasy Problem
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/30214
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드
# 시간복잡도: O(1) / 공간복잡도: O(1)

s1, s2 = map(int, input().split())

if s1 * 2 >= s2:
    print('E')
else:
    print('H')
