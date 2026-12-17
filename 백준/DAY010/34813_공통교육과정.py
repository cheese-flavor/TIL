# 플랫폼: 백준
# 회차: DAY010
# 문제: 34813 공통교육과정
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/34813
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 직접 풀이
# 시간복잡도: O(N) / 공간복잡도: O(N)

s = input()
if s[0] == 'F':
    print('Foundation')
elif s[0] == 'C':
    print('Claves')
elif s[0] == 'V':
    print('Veritas')
else:
    print('Exploration')
