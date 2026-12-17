# 플랫폼: 백준
# 회차: DAY010
# 문제: 34052 체육은 수학과목 입니다 2
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/34052
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 직접 풀이
# 시간복잡도: O(1) / 공간복잡도: O(1)

answer = 0
for _ in range(4):
    answer += int(input())
if answer <= 1500:
    print('Yes')
else:
    print('No')
