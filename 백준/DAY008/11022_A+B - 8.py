# 플랫폼: 백준 (BOJ)
# 회차: DAY008
# 문제 번호: 11022
# 문제명: A+B - 8
# 난이도: Bronze V (학습 배정 기준)
# 링크: https://acmicpc.net/problem/11022
# 채점 결과: 정답 (사용자 확인, 제출 페이지 독립 검증 미실시)
# 시간복잡도: O(T)
# 공간복잡도: O(1)

t=int(input())
for i in range(t):
    a, b= map(int,input().split())
    print(f'Case #{i+1}: {a} + {b} = {a+b}')
