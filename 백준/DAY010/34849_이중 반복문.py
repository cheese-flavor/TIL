# 플랫폼: 백준
# 회차: DAY010
# 문제: 34849 이중 반복문
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/34849
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 최종 코드 (AI 수정·설명 참고)
# 시간복잡도: O(1) / 공간복잡도: O(1)

n = int(input())

if 10**8 >= n**2:
    print('Accepted')
else:
    print('Time limit exceeded')
