# 삼성코테 BOJ·CodeTree 통합 학습 진도

## 12-12 Day 17 마감 — 현행 최우선

- Day 17(12/11~12) 신규 3문제 정답(사용자 보고): 아기 바다거북의 대모험, 아기 고래의 첫 항해, 수하물 컨베이어 벨트. [Day 17 코드·리뷰](solutions/day17/README.md). 독립 채점 및 독립 재구현 미확인.
- 대표 18/20(90%), CodeTree 18/40, BOJ 27/45, 전체 45/85. Day 15 메두사 채점 미확인 제외.
- 사용자 최종 일정 변경: Day 17 복습 미실시, Day 18(12/12) 오전 전체 누적 복습 및 구현 구조 암기 먼저 → 남은 문제 호수의 물결 1개 → 저녁 전체 복습 및 암기 반복. 12/13 시험. Day 18 새 채팅은 신규 문제 안내 대신 오전 복습부터 시작. 신규 문제 유형·힌트 사전 비공개.
- [Day 17 복습 이월 목록](solutions/day17/IMPLEMENTATION_REVIEW.md)과 기존 누적 복습 전부 유지. 최근 CodeTree 2022~2026 범용 구현 중심, BFS/DFS 기본 골격 및 변형 최우선. deque()와 append() 분리, 시작점 방문 처리, 첫/마지막 방향, dist/parent, 역방향 및 다중 시작점 BFS, 연결 요소 및 백트래킹, 실제 이동과 재귀 복귀 구분.
- 동시 이동·충돌·빈칸 연쇄, while/changed, 상태 분리, 정렬 lambda, 회전·상대좌표·최소 정사각형, 중복 while/종료 갱신을 직접 재작성. 오전 구조 암기 및 무힌트 구현, 저녁 재시험 및 빠른 회상. 수면·시험 컨디션 우선.

## Day 17 두 번째 문제 완료 — 현행

- 아기 고래의 첫 항해 정답(사용자 보고), [코드·리뷰](solutions/day17/codetree/baby-whale-first-voyage/README.md). 최종 코드는 마지막 공유 코드와 확인된 초기 방문 처리 수정으로 재구성, 독립 검증 미수행.
- 대표 17/20, CodeTree 17/40, BOJ 27/45, 전체 44/85. 메두사 미확인 제외.
- 다음 수하물 컨베이어 벨트 1문제 후 누적 복습. Day 18 호수의 물결 1문제 및 최종 복습.
- BFS 큐 초기화는 q = deque() 후 q.append((...))로 분리. 시작 좌표 삽입과 방문 처리 한 쌍, 실제 방문과 탐색 방문 분리, 마지막 방향 저장, 실제 이동과 DFS 복귀 구분을 복습에 추가.

## 12-11 Day 17 진행 중 — 현행 최우선

- 아기 바다거북의 대모험: 해저 화산 지대 정답(사용자 보고), 독립 채점 미확인. [제출 원본·리뷰](solutions/day17/codetree/a-little-sea-turtles-big-adventure/README.md).
- 사용자 일정 변경: Day 17(12/11) 아기 고래의 첫 항해 → 수하물 컨베이어 벨트, 이후 전체 누적 복습 및 범용 구현 구조 암기. Day 18(12/12) 호수의 물결 1문제 후 최종 복습. 12/13 시험. 최초 안내 유형·힌트 비공개.
- BFS/DFS 기본 골격 무힌트 재작성과 응용(첫 이동 좌표, dist, 역방향 BFS, parent, 다중 시작점, 연결 요소, 백트래킹, 재귀 전파), 연쇄 반응 while/changed, 점유 상태와 지형 분리 우선. 이전 누적 항목 유지.
- 기록상 대표 16/20, CodeTree 16/40, BOJ 27/45, 전체 43/85. Day 15 메두사 채점 미확인 제외. 기존 일정·이력은 아래 보존.

## 12-11 Day 16 마감 — 현행 최우선

- Day 16(12/10~11) 2025년 대표 4개 정답(사용자 보고): 민트 초코 우유, 미생물 연구, 택배 하차, AI 로봇청소기. [코드·리뷰](solutions/day16/README.md). 독립 채점 및 독립 재구현 미확인.
- Day 17(12/11): **신규 문제 먼저**. 2026년 대표 4개(아기 바다거북의 대모험: 해저 화산 지대 → 아기 고래의 첫 항해 → 수하물 컨베이어 벨트 → 호수의 물결). 최초 안내 유형·힌트 비공개. 이후 전체 누적 복습(이월 포함).
- Day 18(12/12): 신규 없이 최종 복습, 12/13 시험. Day 16 복습 미실시분 Day 17 이후로 이월. [Day 16 복습 목록](solutions/day16/IMPLEMENTATION_REVIEW.md).
- 정렬은 lambda 우선 사용(기존 튜플 방식도 가능). BFS 무힌트 재구현 최우선: dist, 목적지 선택, occupied, 역방향 BFS, parent, 다중 시작점. DFS 및 기존 백준·코드트리 전체 취약 패턴 유지.
- 저장소 기존 Day 14 정답 11개 + Day 16 4개 = 확인 가능한 대표 15/20, CodeTree 15/40, BOJ 27/45, 전체 42/85. Day 15 메두사 채점 상태는 이 기록에서 미확인으로 집계 제외. 이전 일정은 아래 역사 기록으로 보존.


## 12-09 Day 14 마감 — 현행 최우선 변경

- Day 14 기출 3개 정답(사용자 보고 및 기존 Passed 커밋 확인): 고대 문명 유적 탐사, 마법의 숲 탐색, 미지의 공간 탈출. 대표 11/20, 잔여 9. 마지막 문제는 전체 해설 의존으로 독립 재풀이 최우선.
- 12/8~11 대표 하루 3개, 토요일(12/12) 신규 없이 전체 오답·구현 집중 복습, 12/13 시험. 이전 Day 16 복습 전용/Day 17~18 배정은 아래 현행 일정으로 대체(기록은 보존).
- Day 15 (12/9): **누적 복습 먼저**(Day 12부터의 모든 항목 유지, Day 14 미실시 복습 이월, 미지의 공간 탈출 구조 설계/재구현, BFS·DFS 무힌트, 함수화), 이후 메두사와 전사들 → 민트 초코 우유 → 미생물 연구.
- Day 16 (12/10): 택배 하차 → AI 로봇청소기 → 아기 바다거북의 대모험: 해저 화산 지대.
- Day 17 (12/11): 아기 고래의 첫 항해 → 수하물 컨베이어 벨트 → 호수의 물결.
- Day 18 (12/12): 전체 정답 문제 흐름 회상, 누적 오답 및 핵심 구현 무힌트 재작성. 신규 없음.
- 매일 기존 누적 복습 유지, Day 15부터 복습 우선 후 신규 풀이. 시간 부족 시 미완료 이월, 복습 보호. 신규 문제는 첫 안내 유형/힌트 비공개. [Day 14 복습 기록](solutions/day14/IMPLEMENTATION_REVIEW.md).


- 학습 과정: **12-13 시험 / Day 11~18 회차별 1문제 정답 전략**. [현행 최종 계획](PLAN_EXAM_FOCUS.md) 우선(12-05 수정).
- 현재 상태: **Day 16 마감(2025년 4문제 정답) / Day 17 신규 4문제 우선, 이후 전체 복습**
- 학습 규칙: [CHAT_GUIDE.md](CHAT_GUIDE.md)
- 배정: 통합 85개, 기록상 정답 42개, 잔여 43개. BOJ 잔여 18개 시험 후. CodeTree 대표 기록 15/20, Day 15 채점 미확인 제외.
- 백준 채점 정답: **27문제 기록됨** (사용자 정답 보고 기준; 독립 채점 검증 미수행)
- 전체 진도: 정답 42/85(49.4%), BOJ 27/45, CodeTree 15/40, 대표 15/20(75%). 사용자 보고 기준, Day 15 미확인 제외.
- Day 01 solved.ac 수동 갱신: 미확인
- Day 02 solved.ac 수동 갱신: 미확인
- Day 03 solved.ac 수동 갱신: 미확인
- Day 04 solved.ac 수동 갱신: 미확인
- Day 05 solved.ac 수동 갱신: 미확인
- Day 06 solved.ac 수동 갱신: 미확인
- Day 08 solved.ac 수동 갱신: 미확인
- Day 09 solved.ac 수동 갱신: 미확인
- Day 10 solved.ac 수동 갱신: 미확인
- Day 11 solved.ac 수동 갱신: 미확인
- Day 12 solved.ac 수동 갱신: 미확인
- Day 13 solved.ac 수동 갱신: 미확인
- Day 14 solved.ac 수동 갱신: 미확인
- Day 16 solved.ac 수동 갱신: 미확인
- 확인 방법: 사용자가 지정 플랫폼에 직접 제출하고 정답 결과를 채팅에 보고; `BOJ 정답(사용자 보고)` 또는 `CodeTree 정답(사용자 보고)`로 명시. 미해결은 정답 집계에 넣지 않음.
- 이전 CodeTree 자료: `삼성역량준비/`의 기존 PLAN/solutions와 `TIL/codetree/` 보존

## 문제별 학습 기록

| Day | 날짜 | 백준 번호·문제 | 당시 확인 티어 | 독립 시도(분) | 제출 결과 및 증거 | 힌트/리뷰 | GitHub 코드·기록 | 재풀이 |
| --- | --- | --- | --- | ---: | --- | --- | --- | --- |
| 01 | 2026-11-24 | [13458 시험 감독](https://www.acmicpc.net/problem/13458) | Bronze II (공개 자료 기준) | 권장 30분 (실측 미기록) | **BOJ 정답(사용자 보고)** / 독립 검증 미수행 | 음수 잔여인원 예외·분기 순서 교정 / O(n) 시간·공간 | [day01/13458 코드·리뷰](solutions/day01/13458/README.md) | 미정 |
| 01 | 2026-11-24 | [14501 퇴사](https://www.acmicpc.net/problem/14501) | Silver III (공개 자료 기준) | 권장 40~45분 (실측 미기록) | **BOJ 정답(사용자 보고)** / 독립 검증 미수행 | 재귀 상태·선택/미선택·종료·가지치기 / 시간 O(2^N), 공간 O(N) | [day01/14501 코드·리뷰](solutions/day01/14501/README.md) | 권장: 다음 복습 세션, 실제 날짜 미정 |
| 02 | 2026-11-24~25 | [14888 연산자 끼워넣기](https://www.acmicpc.net/problem/14888) | Silver I (계획값) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 독립 if·상태 복원·음수 정수 나눗셈 | [코드·리뷰](solutions/day02/14888/README.md) | 미정 |
| 02 | 2026-11-24~25 | [14889 스타트와 링크](https://www.acmicpc.net/problem/14889) | Silver I (계획값) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 조합 DFS·선수 번호·대칭 제거 | [코드·리뷰](solutions/day02/14889/README.md) | 미정 |
| 02 | 2026-11-24~25 | [14503 로봇 청소기](https://www.acmicpc.net/problem/14503) | Gold V (계획값) | 실측 미기록 | **BOJ 정답(DFS, 사용자 보고)** / 제출 원문 미확보 / while 미확인 | 방향 배열·반시계 회전·return·반복문 | [코드·리뷰](solutions/day02/14503/README.md) | while 제출 확인 |
| 02 | 2026-11-24~25 | [14891 톱니바퀴](https://www.acmicpc.net/problem/14891) | Gold V (계획값) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 풀이 버전별 채점 미확인 | 회전 전 접점·문자열·0-based 인덱스 | [코드·리뷰](solutions/day02/14891/README.md) | 미정 |
| 03 | 2026-11-25 | [15686 치킨 배달](https://www.acmicpc.net/problem/15686) | Gold V (공개 자료 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 실제 제출 원문 미대조 | 조합 DFS·리스트 복사·M개 선택 근거·거리 계산 | [코드·리뷰](solutions/day03/15686/README.md) | 미정 |
| 03 | 2026-11-25 | [20055 컨베이어 벨트 위의 로봇](https://www.acmicpc.net/problem/20055) | Gold V (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 실제 제출 원문 미대조 | 리스트 회전·pop 반환값·목적지 내구도·하차 처리 | [코드·리뷰](solutions/day03/20055/README.md) | 미정 |
| 03 | 2026-11-26 | [21608 상어 초등학교](https://www.acmicpc.net/problem/21608) | Gold V (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 실제 제출 원문 미대조 | 빈자리 후보·우선순위·만족도·튜플 비교 개선 | [코드·리뷰](solutions/day03/21608/README.md) | 개선 코드 복습 |
| 03 | 2026-11-26 | [21610 마법사 상어와 비바라기](https://www.acmicpc.net/problem/21610) | Gold V (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 실제 제출 원문 미대조 | 순환 좌표·이전/이후 상태 분리·비 내리기와 물복사 분리 | [코드·리뷰](solutions/day03/21610/README.md) | 미정 |
| 04 | 2026-11-27 | [3190 뱀](https://www.acmicpc.net/problem/3190) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 리스트 구조·사과 제거·방향 전환 시점 | [코드·리뷰](solutions/day04/3190/README.md) | 미정 |
| 04 | 2026-11-27 | [14499 주사위 굴리기](https://www.acmicpc.net/problem/14499) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 면 ID·점수 분리·두 축 동기화·입력 및 인덱스 | [코드·리뷰](solutions/day04/14499/README.md) | 미정 |
| 04 | 2026-11-27 | [14500 테트로미노](https://www.acmicpc.net/problem/14500) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | DFS 방문·복원·T형 중심 유지 분기 | [코드·리뷰](solutions/day04/14500/README.md) | 미정 |
| 04 | 2026-11-27 | [14502 연구소](https://www.acmicpc.net/problem/14502) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 조합·영역 DFS, return 및 종료 조건, 행별 복사 | [코드·리뷰](solutions/day04/14502/README.md) | DFS 복습 권장 |
| 05 | 2026-11-27 | [16234 인구 이동](https://www.acmicpc.net/problem/16234) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 연합 DFS·방문 유지·종료 조건·재귀 깊이 | [코드·리뷰](solutions/day05/16234/README.md) | 미정 |
| 05 | 2026-11-28 | [17140 이차원 배열과 연산](https://www.acmicpc.net/problem/17140) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 딕셔너리 빈도·다중 정렬·전치·시간 경계 | [코드·리뷰](solutions/day05/17140/README.md) | 미정 |
| 05 | 2026-11-29 | [17144 미세먼지 안녕!](https://www.acmicpc.net/problem/17144) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 부분 수정 후 통과, 제출 원문 미대조 | 동시 확산·순환 이동·인접 좌표 전처리·시간초과 개선 | [코드·리뷰](solutions/day05/17144/README.md) | 미정 |
| 05 | 2026-11-29 | [20056 마법사 상어와 파이어볼](https://www.acmicpc.net/problem/20056) | Gold IV (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 순환 좌표·칸별 독립 리스트·홀짝 판정·최종 상태 합산 | [코드·리뷰](solutions/day05/20056/README.md) | 미정 |

| 06 | 2026-11-30~12-01 | [14890 경사로](https://www.acmicpc.net/problem/14890) | Gold III (계획 기준) | 약 120분 (초기 시도 사용자 추정, 총시간 미측정) | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 1차원 상태 배열·설치 방향·중복·경계·단락 평가 | [코드·리뷰](solutions/day06/14890/README.md) | 우선 복습 권장 |

| 06 | 2026-12-01 | [15683 감시](https://www.acmicpc.net/problem/15683) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 제출 원문 미대조 | 방향 조합 DFS·격자 복제·감시 함수·종료 조건의 count 초기화 | [코드·리뷰](solutions/day06/15683/README.md) | 다음 학습일 재풀이(사용자 희망) |

| 08 | 2026-12-02~03 | [15684 사다리 조작](https://www.acmicpc.net/problem/15684) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 실제 제출 원문 미확보 | 조합 DFS·인덱스·홀짝 및 불일치 가지치기 | [복원 코드·리뷰](solutions/day08/15684/README.md) | check·DFS 독립 재구현 권장 |
| 08 | 2026-12-02~03 | [15685 드래곤 커브](https://www.acmicpc.net/problem/15685) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 실제 제출 원문 미대조 | 방향 역순·좌표 일관성·함수 연결 | [복원 코드·리뷰](solutions/day08/15685/README.md) | 함수 연결 복습 권장 |

| 09 | 2026-12-03 | [16235 나무 재테크](https://www.acmicpc.net/problem/16235) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 리스트 PyPy3, AI 제공 그룹화 Python3 / 제출 원문 미대조 | 일괄 갱신·나이별 개수 그룹화 | [코드·리뷰](solutions/day09/16235/README.md) | 그룹화 독립 재구현 권장 |
| 09 | 2026-12-03 | [16236 아기 상어](https://www.acmicpc.net/problem/16236) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 공유 코드 보존, 제출 원문 미대조 | BFS·방문 초기화·튜플 우선순위·초기 9 제거 | [코드·리뷰](solutions/day09/16236/README.md) | BFS 독립 재구현 권장 |

| 09 | 2026-12-03 | [17142 연구소 3](https://www.acmicpc.net/problem/17142) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 공유 코드 보존, 제출 원문 미대조 | 조합 DFS·다중 시작점 BFS·빈칸 감염 | [코드·리뷰](solutions/day09/17142/README.md) | 함수 연결 독립 재구현 권장 |

| 09 | 2026-12-03 | [17779 게리맨더링 2](https://www.acmicpc.net/problem/17779) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 분류 교체 적용, 최종 원문 미확보 | 4중 반복·경계 채우기·break/continue | [복원 코드·리뷰](solutions/day09/17779/README.md) | 경계 및 분류 독립 재구현 권장 |

| 09 | 2026-12-03(자정 이후) | [23288 주사위 굴리기 2](https://www.acmicpc.net/problem/23288) | Gold III (계획 기준) | 실측 미기록 | **BOJ 정답(사용자 보고)** / 공유 코드 보존, 제출 원문 미대조 | BFS 점수 사전 계산·주사위 회전·위치 초기화 | [코드·리뷰](solutions/day09/23288/README.md) | 회전 및 사전 계산 독립 재구현 권장 |

## CodeTree 문제별 학습 기록

| Day | 날짜 | 문제 | 난이도 | 결과 | 리뷰 및 코드 |
| --- | --- | --- | --- | --- | --- |
| 10 | 2026-12-04 | [나무박멸](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/tree-kill-all/description) | L12 (계획 기준) | **CodeTree 정답(사용자 보고)** / 독립 검증 미수행 | [사용자 코드·리뷰·DFS 비교](solutions/day10/codetree/tree-kill-all/README.md) |

| 10 | 2026-12-04~05 | [예술성](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/artistry/description) | L13 (계획 기준) | **CodeTree 정답(사용자 보고)** / 제출 원문 미확보·복원 코드 | [코드·리뷰](solutions/day10/codetree/artistry/README.md) |

| 11 | 2026-12-05 | [싸움땅](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/battle-ground/description) | L14 (계획 기준) | **CodeTree 정답(사용자 보고)** / 독립 검증 미수행 | [코드·리뷰](solutions/day11/codetree/battle-ground/README.md) |

| 11 | 2026-12-05~06 | [코드트리 빵](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mon-bread/description) | L14 (계획 기준) | **CodeTree 정답(사용자 보고)** / 제출 원문 미확보·들여쓰기 수정 복원 | [코드·리뷰](solutions/day11/codetree/codetree-mon-bread/README.md) |

| 12 | 2026-12-06~07 | [포탑 부수기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/destroy-the-turret/description) | L15 (저장소 기록) | **CodeTree 정답(사용자 보고)** / Passed 커밋 확인, 독립 채점 미수행 | [코드·리뷰](solutions/day12/codetree/destroy-the-turret/README.md) |
| 12 | 2026-12-07 | [메이즈 러너](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/maze-runner/description) | L13 (저장소 기록) | **CodeTree 정답(사용자 보고)** / Passed 커밋 확인, 독립 채점 미수행 | [코드·리뷰](solutions/day12/codetree/maze-runner/README.md) |

| 13 | 2026-12-07 | [왕실의 기사 대결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/royal-knight-duel/description) | L13 (계획 기준) | **CodeTree 정답(사용자 보고)** / 기존 Passed 커밋 확인(64ms, 17MB), 독립 채점 미수행 | [코드·리뷰](solutions/day13/codetree/royal-knight-duel/README.md) |
| 13 | 2026-12-07 | [루돌프의 반란](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rudolph-rebellion/description) | L14 (계획 기준) | **CodeTree 정답(사용자 보고)** / 기존 Passed 커밋 확인(222ms, 18MB), 독립 채점 미수행 | [코드·리뷰](solutions/day13/codetree/rudolph-rebellion/README.md) |
| 13 | 2026-12-07~08 | [고대 문명 유적 탐사](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ancient-ruin-exploration/description) | L12 (계획 기준) | 문제 해석·설계 일부 / 미정답, Day 14 이월 | [Day 13 요약](solutions/day13/README.md) |

| 14 | 2026-12-08~09 | [고대 문명 유적 탐사](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ancient-ruin-exploration/description) | L12 (기존 카탈로그) | **CodeTree 정답(사용자 보고)** / 기존 Passed 커밋 확인(115ms, 18MB), 독립 채점 미수행 | [코드·리뷰](solutions/day14/codetree/ancient-ruin-exploration/README.md) · 힌트 후 구현 |
| 14 | 2026-12-08~09 | [마법의 숲 탐색](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/magical-forest-exploration/description) | L13 (기존 카탈로그) | **CodeTree 정답(사용자 보고)** / 기존 Passed 커밋 확인(277ms, 24MB), 독립 채점 미수행 | [코드·리뷰](solutions/day14/codetree/magical-forest-exploration/README.md) · 힌트 후 구현 |
| 14 | 2026-12-08~09 | [미지의 공간 탈출](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/escape-unknown-space/description) | L14 (기존 카탈로그) | **CodeTree 정답(사용자 보고)** / 기존 Passed 커밋 확인(57ms, 17MB), 독립 채점 미수행 | [코드·리뷰](solutions/day14/codetree/escape-unknown-space/README.md) · 전체 해설 의존·독립 재풀이 최우선 |

## Day 진행표

| Day | 문제 수 | 진도 | 비고 |
| --- | ---: | --- | --- |
| [BOJ Day 01](solutions/day01/README.md) | 2문제 계획 / 2문제 정답 | **완료** | 13458·14501 정답(사용자 보고), solved.ac 갱신 미확인 |
| [BOJ Day 02](solutions/day02/README.md) | 4문제 학습 / 4문제 정답 | **완료** | 4문제 정답(사용자 보고), 실제 제출 코드 미대조, solved.ac 갱신 미확인 |
| [BOJ Day 03](solutions/day03/README.md) | 4문제 계획 / 4문제 정답 | **완료** | 4문제 정답(사용자 보고), 실제 제출 원문 미대조, solved.ac 갱신 미확인 |
| [BOJ Day 04](solutions/day04/README.md) | 4문제 계획 / 4문제 정답 | **완료** | 4문제 정답(사용자 보고), 제출 원문 미대조, solved.ac 갱신 미확인 |
| [BOJ Day 05](solutions/day05/README.md) | 4문제 계획 / 4문제 정답 | **완료** | 4문제 정답(사용자 보고), 제출 원문 미대조, solved.ac 갱신 미확인 |
| [BOJ Day 06](solutions/day06/README.md) | 4문제 계획 / 2문제 정답 | **마감 (부분 완료)** | 14890·15683 정답(사용자 보고); 15684·15685 Day 07 이월; 15683 다음 학습일 재풀이 |
| Day 07 (BOJ 복습) | 신규 0 / 복습 55분 | 시작 대기 | 2026-12-02 · 기존 20문제 흐름·DFS·return·복원 |
| [Day 08 (BOJ)](solutions/day08/README.md) | 9문제 후보 / 2문제 정답 | **마감 (부분 완료)** | 15684·15685 정답(사용자 보고), 7개 이월 |
| [Day 09 (BOJ)](solutions/day09/README.md) | 16문제 후보 / 5문제 정답 | **마감 (부분 완료)** | 16235·16236·17142·17779·23288 정답(사용자 보고), 21609 미시도·시험 후 이월 |
| [Day 10 (CodeTree)](solutions/day10/README.md) | 5문제 후보 / 2문제 정답 | 마감 (부분 완료) | 2026-12-04~05 · 나무박멸·예술성 정답(사용자 보고), 3개 미시도 이월 후보 |
| [Day 11 (CodeTree)](solutions/day11/README.md) | 3문제 대표 / 2문제 정답 | **마감 (부분 완료)** | 싸움땅·코드트리 빵 정답(사용자 보고), 포탑 부수기 이월 |
| [Day 12 (CodeTree)](solutions/day12/README.md) | 4문제 후보 / 2문제 정답 / 복습 1 | **마감 (부분 완료)** | 포탑 부수기·메이즈 러너 정답, 왕실의 기사 대결·루돌프의 반란 Day 13 이월 |
| [Day 13 (CodeTree)](solutions/day13/README.md) | 2문제 정답 / 구현 복습 13/16 | **마감 (부분 완료)** | 2026-12-07~08 · 고대 문명 유적 탐사 해석 후 이월, 나머지 2개 미시도 |
| [Day 14 (CodeTree)](solutions/day14/README.md) | 3문제 정답 | **마감** | 누적 복습 Day 15 첫 순서 이월 |
| Day 15 (CodeTree) | 복습 먼저 + 대표 3문제 | 예정 | 12/9 |
| [Day 16 (CodeTree)](solutions/day16/README.md) | 2025 대표 4문제 정답 | **마감** | 누적 복습 Day 17 신규 풀이 후 이월 |
| Day 17 (CodeTree) | 대표 3문제 + 누적 복습 | 예정 | 12/11 |
| Day 18 (CodeTree) | 전체 오답·구현 복습, 신규 0 | 예정 | 12/12 |
| 시험 | 0문제 | 예정 | 2026-12-13(일) |

## 이월 및 재풀이 목록

- Day 13 마감: 왕실의 기사 대결·루돌프의 반란 정답(사용자 보고 및 기존 Passed 커밋 확인). 고대 문명 유적 탐사 해석 중, 마법의 숲 탐색·미지의 공간 탈출 미시도 → Day 14 이후 순차 이월. [누적 복습 기록](solutions/day13/IMPLEMENTATION_REVIEW.md): 13/16 힌트·수정 후 완료, 무힌트 숙련 미검증. 남은 역방향 BFS·경로 복원, 동시 갱신·ID, 방향·순환 좌표 다음 복습으로 이월.

- Day 12 마감: 포탑 부수기·메이즈 러너 정답(사용자 보고 및 GitHub Passed 커밋 확인); 왕실의 기사 대결·루돌프의 반란 Day 13 이월. 코드트리 빵은 개념 복습만 완료, 재구현 보류. [취약 개념 복습 계획](REVIEW_EXAM_FOCUS.md) Day 13부터 적용. 12-07 추가 결정: 문제 풀이 후 마감 누적 구현 복습, BFS·DFS 매일 재작성 및 [구현 패턴 훈련 목록](IMPLEMENTATION_REVIEW.md) 갱신. 기존 Day 11 이월 포탑 부수기 해소.

- Day 11 마감 사용자 결정: Day 12 첫 순서 코드트리 빵 복습(역방향 BFS, 반환값, 동률, 시간별 처리), 다음 포탑 부수기(미시도) 이월. 기존 Day 12 배정은 삭제하지 않음. 시간 부족 시 이후 Day로 이월.

- Day 10 미시도: 싸움땅·코드트리 빵 Day 11 정답(사용자 보고), 술래잡기는 예술성 정답 회차의 추가 후보로 보존. 실제 정답 집계 제외.

- BOJ Gold I 이상 예비 7개: [5373 큐빙](https://acmicpc.net/problem/5373) · [21611 마법사 상어와 블리자드](https://acmicpc.net/problem/21611) · [23289 온풍기 안녕!](https://acmicpc.net/problem/23289) · [23290 마법사 상어와 복제](https://acmicpc.net/problem/23290) · [23291 어항 정리](https://acmicpc.net/problem/23291) · [13460 구슬 탈출 2](https://acmicpc.net/problem/13460) · [17143 낚시왕](https://acmicpc.net/problem/17143); 미학습 상태 보존, 시험 후 진행.

- Day 06 이월 15684·15685는 Day 08 정답(사용자 보고). Day 08 이월 중 16235·16236·17142·17779는 Day 09 정답(사용자 보고). 마지막 23288·21609를 선택(최근 기출 우선, Gold I 이상 제외). 23288 정답(사용자 보고), 21609 미시도·시험 후 이월(2026-12-04 사용자 결정). 이후 미해결 BOJ는 시험 후 유지. Day 10부터 CodeTree만 진행. 2026-12-04 사용자 결정으로 2022→2023→2024→2025→2026년 순서로 재배정(문제 수 및 기존 정답 유지).
- 기존 감시·경사로 복습 요청은 보존. 별도 신규 문제로 재배정하지 않으며 개념 점검에만 사용.
- 실제 정답, 전체 구현, 핵심 구현, 설계 검토, 미시도 및 이해도 별도 기록. 미완료는 시험 후 이어갈 후보로 유지.
- Day 마감 시 당일 전체 문제 복기 및 [solved.ac 연동 설정](https://solved.ac/settings/integrations) 안내. 사용자 직접 갱신·보고 여부 별도 기록.

- 2026-12-05 변경: 회차별 쉬운 문제 1개 우선, 대표 18개 신규 배정. 추가 20개는 복습 완료 후 최신 순 또는 시험 후. 이전 BOJ 미해결 18개 및 기존 정답 기록 보존.
