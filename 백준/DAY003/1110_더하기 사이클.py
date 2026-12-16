# 플랫폼: 백준 (BOJ)
# 회차: DAY003
# 문제 번호: 1110
# 문제명: 더하기 사이클
# 난이도: Bronze I (기존 배정)
# 링크: https://acmicpc.net/problem/1110
# 채점 결과: 이전 학습 기록상 정답, 독립 검증 미실시
# 코드 출처: 사용자 제출 메시지
# 시간복잡도: O(k), k=사이클 길이
# 공간복잡도: O(1)

n = int(input())
answer = str(n)
count = 0

while True:
    if len(answer) == 1:
        answer = '0' + answer
    answer = answer[1]+str((int(answer[0])+int(answer[1]))%10) 
    count += 1
    
    if int(answer) == n:
        print(count)
        break
