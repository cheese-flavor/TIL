# 플랫폼: 백준 (BOJ)
# 회차: DAY003
# 문제 번호: 11943
# 문제명: 파일 옮기기
# 난이도: Bronze IV (기존 배정)
# 링크: https://acmicpc.net/problem/11943
# 채점 결과: 이전 학습 기록상 정답, 독립 검증 미실시
# 코드 출처: 이전 리뷰 인용
# 시간복잡도: O(1)
# 공간복잡도: O(1)

a, b = map(int, input().split())
c, d = map(int, input().split())
print(min(a+d, b+c))
