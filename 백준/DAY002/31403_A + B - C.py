# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 31403 - A + B - C
# 난이도: Bronze IV (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/31403
# 채점: 정답 (사용자 확인)
# 시간복잡도: O(1) (입력 범위 기준)
# 공간복잡도: O(1) (입력 범위 기준)

a = int(input())
b = int(input())
c = int(input())

print(a+b-c)
print(int(str(a)+str(b)) - c)
