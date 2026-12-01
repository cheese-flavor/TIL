# 삼성코테 12월 13일 시험 대비 — 구조 체득 및 최신 기출 우선 계획

- 2026-12-01 변경: 기존 전량 완주 계획 대신 구현 구조 체득 및 최신 기출 대응을 최우선. 진행 중 Day 07부터 학습 방식 변경, 날짜별 신규 배정은 Day 08(12-02)부터 적용.
- GitHub 확인 기준 Day 06 마감: BOJ 20문제 정답(사용자 보고); 15684·15685 이월, 15683 재풀이 예정. Day 07은 진행 중으로 채팅 및 실제 제출 결과 확인 후 반영하며 완료 추정 금지.
- 이전 [시험 직전 계획](PLAN_EXAM_20261213.md) 및 [통합 계획](PLAN_COMBINED_21D.md)의 85개 전체 목록과 과거 기록 유지. 남은 미배정 문제는 시험 후 학습 후보로 보존(정답·학습 완료 아님).
- 12-02~03 백준 구조 집중: 기존 정답 문제 재구현 + 이월/대표 문제 공동 완성. 12-04부터 백준 전체 완료 여부와 무관하게 CodeTree 최신 회차로 전환.
- 12-04~12-12 CodeTree 2026년 8개, 2025년 8개, 2024년 2개 총 18개 우선 후보. 2026 하반기 4개는 마지막 이틀에 보존. 공식 목록 https://www.codetree.ai/en/frequent-problems (2026-12-01 조회); 기출 기반 변형·유사 문제이며 원시험과 동일하다는 보장 없음. 2025/24 레벨·회차는 기존 목록, 안내 시 재확인.
- 시험 12-13(일) 신규 학습 없음. 12-11~12 전체 복습 보호. 하루 2문제 중심(추가 문제 강제 없음), 미완료는 상태 기록 후 우선순위 재조정.

## 학습 방식

1. 최초 안내는 문제 번호/제목/직접 링크/확인 난이도/기출 연도/권장 시간만 제공. 풀이 유형과 접근 사전 공개 금지.
2. BOJ는 독립 고민 15~25분 후 사용자 설계를 듣고 함께 풀이. 문제 상태, 재귀 함수 의미, 종료/return, 선택지, 복원 여부, 가지치기, 복잡도를 작은 예제 손 추적으로 설명. DFS를 모든 문제에 강제하지 않음.
3. 힌트 1개 → 의사코드 → 함수별 코드 빈칸 및 공동 구현 → 요청 시 완성 예제. 사용자가 자기 코드 작성·실행·제출; 플랫폼의 AI 사용 규칙 준수. 완성 코드 모사 제출 강제 금지. 제출 정답과 학습상 구현 완료를 구분.
4. DFS 반복 질문: 함수 한 번 호출의 의미? 인자는 무엇? 다음 선택은? 종료조건은? return은 현재 호출 종료/값 반환/성공 전파 중 무엇? 상태 복원 필요한가? 어디서 답 갱신? 가지치기가 안전한 이유?
5. 풀이 직후 5~10분 코드 없이 핵심 구조 설명/재작성. 다음 날 15분 이전 개념 재현. 당일 마감 30~45분 문제별 흐름, 실수/반례, 다른 문제에서 적용할 조건, 다음 재풀이 대상 정리.
6. CodeTree는 실전 45~60분 독립 설계·구현(가능한 날 90~120분), 막히면 단계별 동행. 하루 신규 2문제, 각 90~120분 + 이전 약점 15분 + 당일 복기 30~45분. BOJ 집중일은 공동 풀이 60~90분/대표 문제, 복습 포함 3~4시간 권장. 12-11 2문제 4시간 모의 + 복기 60~90분, 12-12 각 60~90분 상한 + 전체 복습 90분, 수면 우선.
7. 평가: 미이해 / 설명 가능 / 힌트 후 재구현 / 독립 재구현, 채점 상태는 별도. 사용자 보고와 독립 검증 구분. GitHub 정답 코드 원본 및 리뷰, 진도 기록, Day 종료 solved.ac 수동 갱신 링크 유지.

## 일자별 우선 문제

| Day | 날짜 | 플랫폼 | 우선 후보 | 학습 운영 |
| --- | --- | --- | --- | --- |
| Day 08 | 2026-12-02 | BOJ | 1 | 15683 감시를 코드 없이 재구현. 14889 또는 15686의 재귀 상태·종료·복원 비교. 15684는 진행 중 코드 이어서 완료; 이미 정답이면 다른 미해결 문제로 교체. |
| Day 09 | 2026-12-03 | BOJ | 2 | 14502 연구소 복습 후 17142를 함께 설계·완성. 15685는 이월 보충이며 시간 부족 시 시험 후로 이동. |
| Day 10 | 2026-12-04 | CodeTree | 2 | 2026 상반기 오전 세트 |
| Day 11 | 2026-12-05 | CodeTree | 2 | 2026 상반기 오후 세트 |
| Day 12 | 2026-12-06 | CodeTree | 2 | 2025 상반기 오전 세트 |
| Day 13 | 2026-12-07 | CodeTree | 2 | 2025 상반기 오후 세트 |
| Day 14 | 2026-12-08 | CodeTree | 2 | 2025 하반기 오전 세트 |
| Day 15 | 2026-12-09 | CodeTree | 2 | 2025 하반기 오후 세트 |
| Day 16 | 2026-12-10 | CodeTree | 2 | 2024 상반기 1번 문제 2개; 부족한 2025~26 문제 우선 대체 가능 |
| Day 17 | 2026-12-11 | CodeTree | 2 | 2026 하반기 오전 세트; 최대 4시간 실전 후 전체 복기 |
| Day 18 | 2026-12-12 | CodeTree | 2 | 2026 하반기 오후 세트; 복습 우선, 피로 시 1문제 실전+1문제 설계 복기 |

## 문제 링크 (풀이 유형 없음)

### Day 08 — 2026-12-02

15683 감시를 코드 없이 재구현. 14889 또는 15686의 재귀 상태·종료·복원 비교. 15684는 진행 중 코드 이어서 완료; 이미 정답이면 다른 미해결 문제로 교체.

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [15684 사다리 조작](https://acmicpc.net/problem/15684) | Gold III | 2018년(대응 기준) | 60~90분 |

### Day 09 — 2026-12-03

14502 연구소 복습 후 17142를 함께 설계·완성. 15685는 이월 보충이며 시간 부족 시 시험 후로 이동.

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [17142 연구소 3](https://acmicpc.net/problem/17142) | Gold III | 2019년(대응 기준) | 60~90분 |
| [15685 드래곤 커브](https://acmicpc.net/problem/15685) | Gold III | 2018년(대응 기준) | 60~90분 |

### Day 10 — 2026-12-04

2026 상반기 오전 세트

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [아기 바다거북의 대모험: 해저 화산 지대](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/a-little-sea-turtles-big-adventure/description) | L12 | 2026년 | 90~120분 |
| [코디의 향수 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/perfume-workshop/description) | L13 | 2026년 | 90~120분 |

### Day 11 — 2026-12-05

2026 상반기 오후 세트

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [아기 고래의 첫 항해](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baby-whale-first-voyage/description) | L12 | 2026년 | 90~120분 |
| [코디의 보석 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/jewel-workshop/description) | L13 | 2026년 | 90~120분 |

### Day 12 — 2026-12-06

2025 상반기 오전 세트

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [민트 초코 우유](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/mint-choco-milk/description) | L12 | 2025년 | 90~120분 |
| [개구리의 여행](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/frog-journey/description) | L13 | 2025년 | 90~120분 |

### Day 13 — 2026-12-07

2025 상반기 오후 세트

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [미생물 연구](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/microbial-research/description) | L13 | 2025년 | 90~120분 |
| [여왕 개미](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/queen-ant/description) | L13 | 2025년 | 90~120분 |

### Day 14 — 2026-12-08

2025 하반기 오전 세트

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [택배 하차](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/delivery-service/description) | L12 | 2025년 | 90~120분 |
| [해적 선장 코디](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/pirate-captain-coddy/description) | L14 | 2025년 | 90~120분 |

### Day 15 — 2026-12-09

2025 하반기 오후 세트

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [AI 로봇청소기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ai-robot/description) | L13 | 2025년 | 90~120분 |
| [가로등 설치](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/street-light-installation/description) | L15 | 2025년 | 90~120분 |

### Day 16 — 2026-12-10

2024 상반기 1번 문제 2개; 부족한 2025~26 문제 우선 대체 가능

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [고대 문명 유적 탐사](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ancient-ruin-exploration/description) | L12 | 2024년 | 90~120분 |
| [마법의 숲 탐색](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/magical-forest-exploration/description) | L13 | 2024년 | 90~120분 |

### Day 17 — 2026-12-11

2026 하반기 오전 세트; 최대 4시간 실전 후 전체 복기

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [수하물 컨베이어 벨트](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baggage-conveyor-belt/description) | L13 | 2026년 하반기 오전 1번 | 90~120분 |
| [코디의 퍼즐 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/cody-puzzle-workshop/description) | L13 | 2026년 하반기 오전 2번 | 90~120분 |

### Day 18 — 2026-12-12

2026 하반기 오후 세트; 복습 우선, 피로 시 1문제 실전+1문제 설계 복기

| 문제 | 난이도(계획) | 기출 연도/회차 | 권장 상한 |
| --- | --- | --- | --- |
| [호수의 물결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/wave-of-lake/description) | L13 | 2026년 하반기 오후 1번 | 60~90분 |
| [식량 보급](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/commissariat/description) | L13 | 2026년 하반기 오후 2번 | 60~90분 |

## 시험 후 이월

- 기존 시험 계획의 모든 미완료·미배정 문제는 원래 목록에서 유지. 현재 Day 07 실제 결과와 이후 학습 결과를 대조하여 정답·학습·미시도 집계. 2024 나머지 및 2022~23, BOJ 잔여 전량 완주를 시험 전 필수 조건으로 두지 않음.
