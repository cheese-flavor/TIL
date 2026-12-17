# 플랫폼: 백준
# 회차: DAY010
# 문제: 29863 Arno's Sleep Schedule
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/29863
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드; 사용자 정답 보고, 두 AI 제공안 중 실제 제출 버전 미확인; 조건문 참고 코드
# 시간복잡도: O(1) / 공간복잡도: O(1)

a = int(input())
b = int(input())

if a > b:
    print(24 - a + b)
else:
    print(b - a)
