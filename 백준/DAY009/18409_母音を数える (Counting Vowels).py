# 플랫폼: 백준
# 회차: DAY009
# 문제: 18409 母音を数える (Counting Vowels)
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/18409
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: 다국어 AI 제공 코드
# 시간 / 공간 복잡도: O(N) / O(N)

n = int(input())
s = input()
count = 0

for ch in s:
    if ch in 'aeiou':
        count += 1

print(count)
