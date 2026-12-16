# 플랫폼: 백준
# 회차: DAY009
# 문제: 25372 성택이의 은밀한 비밀번호
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/25372
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 사용자 직접 풀이
# 시간 / 공간 복잡도: O(N*L) / O(L)

n = int(input())

for _ in range(n):
    a = str(input())
    if 6 <= len(a) <= 9:
        print('yes')
    else:
        print('no')
