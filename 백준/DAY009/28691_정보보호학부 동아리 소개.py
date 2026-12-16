# 플랫폼: 백준
# 회차: DAY009
# 문제: 28691 정보보호학부 동아리 소개
# 난이도: Bronze V (배정 기준)
# 링크: https://acmicpc.net/problem/28691
# 채점: 정답 (사용자 보고; 제출 페이지 독립 검증 미실시)
# 풀이: AI 설명·수정·풀이 참고
# 시간 / 공간 복잡도: O(1) / O(1)

s = input()

clubs = {
    'M': 'MatKor',
    'W': 'WiCys',
    'C': 'CyKor',
    'A': 'AlKor',
    '$': '$clear'
}

print(clubs[s])
