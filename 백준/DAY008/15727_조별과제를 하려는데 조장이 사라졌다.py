# 플랫폼: 백준 (BOJ)
# 회차: DAY008
# 문제 번호: 15727
# 문제명: 조별과제를 하려는데 조장이 사라졌다
# 난이도: Bronze V (학습 배정 기준)
# 링크: https://acmicpc.net/problem/15727
# 채점 결과: 정답 (사용자 확인, 제출 페이지 독립 검증 미실시)
# 시간복잡도: O(1)
# 공간복잡도: O(1)

n = int(input())
if n%5 == 0:
    print(n//5)
else:
    print(1 + n//5)
