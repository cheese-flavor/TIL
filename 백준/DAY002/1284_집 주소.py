# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 1284 - 집 주소
# 난이도: Bronze III (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/1284
# 채점: 정답 (사용자 확인)
# 시간복잡도: O(N) (전체 자릿수 합)
# 공간복잡도: O(L) (최대 입력 길이)

while True:
    num  = input()
    
    if num == '0':
        break
        
    answer = 0
    
    for n in num:
        if n == '1':
            answer += 2
        elif n == '0':
            answer += 4
        else:
            answer += 3
    print(len(num)-1 + 2 + answer)
