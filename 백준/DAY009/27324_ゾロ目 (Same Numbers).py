# 플랫폼: 백준
# 회차: DAY009
# 문제: 27324 ゾロ目 (Same Numbers)
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/27324
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 다국어 AI 제공 코드
# 시간 / 공간 복잡도: O(1) / O(1)

n = int(input())

if n // 10 == n % 10:
    print(1)
else:
    print(0)
