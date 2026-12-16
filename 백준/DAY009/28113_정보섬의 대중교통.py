# 플랫폼: 백준
# 회차: DAY009
# 문제: 28113 정보섬의 대중교통
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/28113
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: AI 설명·수정·풀이 참고
# 시간 / 공간 복잡도: O(1) / O(1)

n, a, b = map(int, input().split())

if a < b:
    print('Bus')
elif a > b:
    print('Subway')
else:
    print('Anything')
