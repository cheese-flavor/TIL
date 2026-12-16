# 플랫폼: 백준
# 회차: DAY009
# 문제: 28701 세제곱의 합
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/28701
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: AI 설명·수정·풀이 참고 / 실제 제출 버전 미확인, 두 참고 방식 보존
# 시간 / 공간 복잡도: 반복 O(N), 공식 O(1) / O(1)

# 참고 코드 1: 반복문
n = int(input())

a = 0
b = 0

for i in range(1, n + 1):
    a += i
    b += i ** 3

print(a)
print(a ** 2)
print(b)

# 참고 코드 2 (독립 실행): 수학 공식
# n = int(input())
# a = n * (n + 1) // 2
# print(a)
# print(a ** 2)
# print(a ** 2)
