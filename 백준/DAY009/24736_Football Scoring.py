# 플랫폼: 백준
# 회차: DAY009
# 문제: 24736 Football Scoring
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/24736
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 다국어 AI 제공 코드
# 시간 / 공간 복잡도: O(1) / O(1)

t, f, s, p, c = map(int, input().split())
a = t*6 + f*3 + s*2 + p + c*2

t, f, s, p, c = map(int, input().split())
b = t*6 + f*3 + s*2 + p + c*2

print(a, b)
