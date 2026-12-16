# 플랫폼: 백준 (BOJ)
# 회차: DAY004
# 문제 번호: 4999
# 문제명: 아!
# 난이도: Bronze V (기존 배정)
# 링크: https://acmicpc.net/problem/4999
# 채점 결과: 이전 학습 기록상 정답, 독립 검증 미실시
# 코드 출처: 사용자 제출 메시지
# 시간복잡도: O(a+b)
# 공간복잡도: O(max(a,b))

a = len(input())
b = len(input())
if a >= b:
    print('go')
else:
    print('no')
