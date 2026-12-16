# 플랫폼: 백준
# 회차: DAY009
# 문제: 28927 Киноманы
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/28927
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 다국어 AI 제공 코드
# 시간 / 공간 복잡도: O(1) / O(1)

t1, e1, f1 = map(int, input().split())
t2, e2, f2 = map(int, input().split())

a = t1 * 3 + e1 * 20 + f1 * 120
b = t2 * 3 + e2 * 20 + f2 * 120

if a > b:
    print('Max')
elif a < b:
    print('Mel')
else:
    print('Draw')
