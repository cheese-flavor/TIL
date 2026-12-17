# 플랫폼: 백준
# 회차: DAY010
# 문제: 34217 찾아오시는 길
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/34217
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 직접 풀이
# 시간복잡도: O(1) / 공간복잡도: O(1)

a, b = map(int, input().split())
c, d = map(int, input().split())

if a+c < b+d:
    print('Hanyang Univ.')
elif a+c > b+d:
    print('Yongdap')
else:
    print('Either')
