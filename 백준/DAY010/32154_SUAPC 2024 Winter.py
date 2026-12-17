# 플랫폼: 백준
# 회차: DAY010
# 문제: 32154 SUAPC 2024 Winter
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/32154
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: AI 제공 참고 코드; 사용자 요청에 따라 AI 전체 풀이
# 시간복잡도: O(1) / 공간복잡도: O(1)

n = int(input())

arr = {
    1: "ABCDEFGHJLM",
    2: "ACEFGHILM",
    3: "ACEFGHILM",
    4: "ABCEFGHLM",
    5: "ACEFGHLM",
    6: "ACEFGHLM",
    7: "ACEFGHLM",
    8: "ACEFGHLM",
    9: "ACEFGHLM",
    10: "ABCFG HLM".replace(" ", "")
}

print(len(arr[n]))
print(*arr[n])
