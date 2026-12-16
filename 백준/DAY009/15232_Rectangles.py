# 플랫폼: 백준
# 회차: DAY009
# 문제: 15232 Rectangles
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/15232
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 사용자 직접 풀이
# 시간 / 공간 복잡도: O(R*C) / O(C)

r = int(input())
c = int(input())

for _ in range(r):
    print('*'*c)
