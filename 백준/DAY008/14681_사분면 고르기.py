# 플랫폼: 백준 (BOJ)
# 회차: DAY008
# 문제 번호: 14681
# 문제명: 사분면 고르기
# 난이도: Bronze V (학습 배정 기준)
# 링크: https://acmicpc.net/problem/14681
# 채점 결과: 정답 (사용자 확인, 제출 페이지 독립 검증 미실시)
# 시간복잡도: O(1)
# 공간복잡도: O(1)

x= int(input())
y= int(input())
if x>0 and y>0:
    print(1)
elif x>0 and y<0:
    print(4)
elif x<0 and y<0:
    print(3)
elif x<0 and y>0:
    print(2)
