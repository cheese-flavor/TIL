# 플랫폼: 백준
# 회차: DAY010
# 문제: 32775 가희와 4시간의 벽 1
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/32775
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 최종 코드 (AI 수정·설명 참고)
# 시간복잡도: O(1) / 공간복잡도: O(1)

a = int(input())
b = int(input())
if a <= b:
    print('high speed rail')
else:
    print('flight')
