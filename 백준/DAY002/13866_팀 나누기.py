# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 13866 - 팀 나누기
# 난이도: Bronze IV (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/13866
# 채점: 수정 후 정답 (사용자 확인)
# 시간복잡도: O(1) (4개 고정)
# 공간복잡도: O(1) (4개 고정)

level = list(map(int, input().split()))
level = sorted(level)

print(abs((level[0]+level[3]) - (level[1]+level[2])))
