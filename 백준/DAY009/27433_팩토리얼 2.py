# 플랫폼: 백준
# 회차: DAY009
# 문제: 27433 팩토리얼 2
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/27433
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: AI 설명·수정·풀이 참고
# 시간 / 공간 복잡도: O(N)회 곱셈 / O(1)개 변수(큰 정수 저장 제외)

n = int(input())
answer = 1

for i in range(1, n + 1):
    answer *= i

print(answer)
