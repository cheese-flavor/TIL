# 플랫폼: 백준
# 회차: DAY010
# 문제: 32498 Call for Problems
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/32498
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드
# 시간복잡도: O(N) / 공간복잡도: O(1)

n = int(input())
count = 0

for _ in range(n):
    x = int(input())

    if x % 2 == 1:
        count += 1

print(count)
