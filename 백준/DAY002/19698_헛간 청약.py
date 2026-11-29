# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 19698 - 헛간 청약
# 난이도: Bronze IV (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/19698
# 채점: 정답 (사용자 확인)
# 시간복잡도: O(1)
# 공간복잡도: O(1)

n, w, h, l = map(int, input().split())
cow = (w//l) * (h//l)
if n >= cow:
    print(cow)
else:
    print(n)
