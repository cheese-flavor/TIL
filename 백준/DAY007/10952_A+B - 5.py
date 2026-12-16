# 플랫폼: 백준 (BOJ)
# 회차: DAY007
# 문제 번호: 10952
# 문제명: A+B - 5
# 난이도: Bronze V (기존 배정)
# 링크: https://acmicpc.net/problem/10952
# 채점 결과: 이전 학습 기록상 정답, 독립 검증 미실시
# 코드 출처: 사용자 제출 메시지
# 시간복잡도: O(T)
# 공간복잡도: O(1)

import sys
while True:
    a, b=map(int,sys.stdin.readline().split())
    if a==0 and b==0:
        break
    print(a+b)
