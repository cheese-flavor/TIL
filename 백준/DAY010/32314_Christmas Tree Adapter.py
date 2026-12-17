# 플랫폼: 백준
# 회차: DAY010
# 문제: 32314 Christmas Tree Adapter
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/32314
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드
# 시간복잡도: O(1) / 공간복잡도: O(1)

a = int(input())
w, v = map(int, input().split())

if w >= a * v:
    print(1)
else:
    print(0)
