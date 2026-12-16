# 플랫폼: 백준
# 회차: DAY009
# 문제: 27959 초코바
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/27959
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 사용자 직접 풀이
# 시간 / 공간 복잡도: O(1) / O(1)

n, m = map(int, input().split())

if n*100 >= m:
    print('Yes')
else:
    print('No')
