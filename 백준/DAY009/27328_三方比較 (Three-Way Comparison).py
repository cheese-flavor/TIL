# 플랫폼: 백준
# 회차: DAY009
# 문제: 27328 三方比較 (Three-Way Comparison)
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/27328
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 다국어 AI 제공 코드
# 시간 / 공간 복잡도: O(1) / O(1)

a = int(input())
b = int(input())

if a < b:
    print(-1)
elif a == b:
    print(0)
else:
    print(1)
