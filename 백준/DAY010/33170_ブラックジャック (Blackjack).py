# 플랫폼: 백준
# 회차: DAY010
# 문제: 33170 ブラックジャック (Blackjack)
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/33170
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드; AI 초기 출력 조건 오류 후 수정
# 시간복잡도: O(1) / 공간복잡도: O(1)

a = int(input())
b = int(input())
c = int(input())

if a + b + c <= 21:
    print(1)
else:
    print(0)
