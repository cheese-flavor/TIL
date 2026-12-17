# 플랫폼: 백준
# 회차: DAY010
# 문제: 30676 이 별은 무슨 색일까
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/30676
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 직접 풀이
# 시간복잡도: O(1) / 공간복잡도: O(1)

n = int(input())

if 620 <= n <= 780:
    print("Red")
elif 590 <= n < 620:
    print("Orange")
elif 570 <= n < 590:
    print("Yellow")
elif 495 <= n < 570:
    print("Green")
elif 450 <= n < 495:
    print("Blue")
elif 425 <= n < 450:
    print("Indigo")
elif 380 <= n < 425:
    print("Violet")
