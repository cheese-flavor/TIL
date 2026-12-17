# 플랫폼: 백준
# 회차: DAY010
# 문제: 30007 라면 공식
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/30007
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 최종 코드 (AI 수정·설명 참고)
# 시간복잡도: O(N) / 공간복잡도: O(1)

n = int(input())

for _ in range(n):
    a, b, x = map(int, input().split())
    print(a*(x-1)+b)
