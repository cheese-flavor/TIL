# 플랫폼: 백준
# 회차: DAY010
# 문제: 30664 Loteria Falha
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/30664
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드
# 시간복잡도: O(N) / 공간복잡도: O(1)

while True:
    n = int(input())

    if n == 0:
        break

    if n % 42 == 0:
        print('PREMIADO')
    else:
        print('TENTE NOVAMENTE')
