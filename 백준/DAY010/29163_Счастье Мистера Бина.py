# 플랫폼: 백준
# 회차: DAY010
# 문제: 29163 Счастье Мистера Бина
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/29163
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드
# 시간복잡도: O(N) / 공간복잡도: O(N)

n = int(input())
arr = list(map(int, input().split()))

even = 0
odd = 0

for num in arr:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

if even > odd:
    print('Happy')
else:
    print('Sad')
