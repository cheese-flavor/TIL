# 플랫폼: 백준 (BOJ)
# 회차: DAY002
# 문제: 1076 - 저항
# 난이도: Bronze II (기존 배정 기준, 최신 메타데이터 미검증)
# 링크: https://acmicpc.net/problem/1076
# 채점: 수정 후 정답 (사용자 확인)
# 시간복잡도: O(1) (색상 10개 고정)
# 공간복잡도: O(1)

arr = [['black', 1], 
       ['brown', 10],
       ['red', 100], 
       ['orange', 1000],
       ['yellow', 10000], 
       ['green', 100000],
       ['blue', 1000000], 
       ['violet', 10000000],
       ['grey', 100000000], 
       ['white', 1000000000]]
answer = ''

for i in range(3):
    color = input()
    for j in range(len(arr)):
        if i != 2:
            if  color == arr[j][0]:
                answer += str(j)
        else:
            if color == arr[j][0]:
                print(int(answer)*arr[j][1])
