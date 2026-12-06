# 메이즈 러너

- [문제](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/maze-runner/description) / 2023 상반기 오후 1번 / L13(저장소 기록)
- CodeTree 정답(사용자 보고), [Passed 커밋](https://github.com/cheese-flavor/TIL/commit/4127ff38c8e68405443b9bc494a4fa4bab5d6d1c) 기록 53ms·17MB. 플랫폼 직접 검증 미수행.
- [solution.py](solution.py): 기존 Passed 커밋 코드 그대로 복사. 상단 주석의 참가자 중복 금지는 오기(실제 중복 허용).

## 접근
- game은 벽 내구도, player 좌표 리스트, er/ec 출구 좌표. 모두 0-based.
- 맨해튼 거리 감소 방향 중 상하 우선 한 칸 이동, 새 리스트로 탈출자 제거. 전원 탈출 즉시 종료.
- size→sr→sc 반복으로 출구 및 참가자 1명 이상 포함 첫 정사각형 선택, found로 중첩 반복 탈출.
- temp에 벽 내구도 감소 및 시계방향 회전 후 복사, 내부 참가자와 출구도 동일 공식 적용(출구는 반복문 밖에서 1회).
- 이동 횟수 누적과 출구 1-based 출력, 회전은 이동 횟수에 미포함.

## 복잡도 및 복습
- 시간 O(K N³ M) 상한(정사각형 후보 O(N³), 참가자 확인 최대 M), 공간 O(N²+M).
- 개선: 불필요한 함수/BFS 없이 메인 흐름 유지. 정사각형 탐색 조건 및 좌표 회전 독립 재작성.
- 반례(논리 점검): 전원 탈출 즉시 종료, 참가자 2명 이상일 때 출구 1회만 회전, 좌상단 0이 아닌 회전 영역, 동일 칸 참가자 중복. 독립 실행 미수행.
