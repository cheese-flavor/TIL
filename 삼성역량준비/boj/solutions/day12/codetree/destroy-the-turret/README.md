# 포탑 부수기

- [문제](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/destroy-the-turret/description) / 2023 상반기 오전 1번 / L15(저장소 기록)
- CodeTree 정답(사용자 보고), [Passed 커밋](https://github.com/cheese-flavor/TIL/commit/b1d24c0ec10e5f4e243310c5ea8a5d89c53b9a37) 기록 199ms·20MB. 플랫폼 직접 검증 미수행.
- [solution.py](solution.py): 기존 Passed 커밋에 저장된 코드 원본 그대로 복사. 주석의 종료 조건 오기는 실제 구현 기준으로 해석.

## 접근
- board/attack 2차원 배열, 살아 있는 좌표를 공격력·음수 공격 시점·음수 행열 합·음수 열 기준 정렬, 양 끝 선택.
- 순환 격자 BFS(우하좌상), 큐 삽입 시 방문 및 parent 저장, 목표에서 출발지까지 역추적(출발지 제외).
- 경로 존재 시 레이저, 없으면 8방향 포탄. involved 집합으로 공격자/피해 칸 제외 정비.
- 공격력 0 이하 비활성 취급; 부서진 칸에 추가 피해가 가도 생존 조건 일관 유지. 생존 수와 정비 수 구분.

## 복잡도 및 복습
- 시간 O(KNM log(NM)), 공간 O(NM).
- 개선: 미사용 tower 제거, 부서진 포탑 피해 제외 및 0 정규화, lambda 대신 정렬 키+좌표 튜플 직접 저장 후 sort().
- 반례(논리 점검): 정비 대상 0개이나 생존 2개 이상, 경계 순환, 공격자가 포탄 대각선에 위치, 동률 경로. 독립 실행 미수행.
- 재구현: deque 원소 형식, parent 역추적 종료, None 반환, and/or, 다중 정렬.
