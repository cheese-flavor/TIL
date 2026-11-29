# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 1598 - 꼬리를 무는 숫자 나열
# 난이도: Bronze III (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/1598
# 채점: 정답 (사용자 확인)
# 시간복잡도: O(1)
# 공간복잡도: O(1)

n, m = map(int, input().split())
print(abs((m-1)%4-(n-1)%4) + abs((m-1)//4-(n-1)//4))
