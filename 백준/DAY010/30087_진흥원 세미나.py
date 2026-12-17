# 플랫폼: 백준
# 회차: DAY010
# 문제: 30087 진흥원 세미나
# 난이도: Bronze V
# 링크: https://acmicpc.net/problem/30087
# 채점 결과: 정답 (사용자 보고; 제출 원문 독립 검증 없음)
# 풀이: 사용자 직접 풀이
# 시간복잡도: O(N) / 공간복잡도: O(1)

n = int(input())
arr = {
    'Algorithm':204,
    'DataAnalysis':207,
    'ArtificialIntelligence':302,
    'CyberSecurity': 'B101',
    'Network':303,
    'Startup':501,
    'TestStrategy':105
}

for _ in range(n):
    s = input()
    print(arr[s])
