# 삼성코테 시험 대비 최종 계획 — 회차별 1문제 정답 전략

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


- 2026-12-05 사용자 결정: Day 11부터 각 회차(연도·상/하반기·오전/오후)의 2개 중 CodeTree 레벨이 낮은 문제 1개 선택. 동률이면 1번 우선(개별 체감 난도와 다를 수 있음). 2022~2026년 20회차/40문제 중 20개 선별. Day 10의 나무박멸·예술성 정답 2개 포함, 신규 18개. 나머지 20개는 추가 후보. 공식 원시험 문제와 동일함 또는 1문제 정답만으로 합격을 보장하지 않음.
- 근거: 기존 [문제 카탈로그](../PROBLEMS.md)의 회차·공식 레벨, [CodeTree 기출 목록](https://www.codetree.ai/en/frequent-problems) 공개 검색 결과(12-05). 목록 본문 전체 직접 열람 제한으로 개별 최신 레벨 전수 재검증 미완료. 당일 원문 확인, 변동 시 같은 회차 내 재선정; 기존 정답도 회차 대표로 인정. 동률은 1번 우선, 필요시 사용자 판단으로 교체. 유형·태그·자료구조·접근 힌트·문제 요약 사전 공개 금지.
- 현재 [진도](PROGRESS.md): BOJ 27/45, CodeTree 8/40 정답(사용자 보고, 독립 채점 확인 아님); 기존 통합 85개 및 BOJ 잔여 18개 시험 후 유지. 기존 Day 01~10 및 과거 CodeTree 기록 변경 없음. 이전 계획은 Git 이력, [시험 직전 계획](PLAN_EXAM_20261213.md), [통합 계획](PLAN_COMBINED_21D.md)에 보존.
- 12-05~09: 2022~25년 미완료 대표 14개, 12-10 Day 16: 누적 복습 전용 및 미완료 대표 보완. 12-11~12: 2026년 상/하반기 대표 각 2개 및 전체 복습. 12-13 시험. 대표 정답 우선, 추가 기출은 여유 시간에만 최신 연도부터. 이전 계획의 2026년 4개씩 강제 배정 폐기.

## Day 12 마감 후 변경 (12-07)

- 포탑 부수기·메이즈 러너 정답(사용자 보고 및 GitHub Passed 커밋 확인, 독립 플랫폼 채점 미수행). 왕실의 기사 대결·루돌프의 반란 Day 13 우선 이월. 기존 배정 유지, 하루 2~3개 목표, 시간 부족 시 계속 이월.
- [취약 개념 복습 계획](REVIEW_EXAM_FOCUS.md) 적용: 신규·이월 문제 풀이 우선, 매일 마감 40~60분 누적 구현 복습. BFS·DFS 기본 코드 매일 작성, 이전·당일 실패 패턴 직접 재구현 및 기록. [구현 패턴 목록](IMPLEMENTATION_REVIEW.md) 지속 갱신. Day 16 누적 복습 및 Day 17~18 실전 유지.

## Day 13 마감 후 변경 (12-08)

- 왕실의 기사 대결·루돌프의 반란 정답(사용자 보고 및 기존 Passed 커밋 확인). 대표 8/20, 잔여 12개. 고대 문명 유적 탐사 해석 일부 진행 후 이월, 마법의 숲 탐색·미지의 공간 탈출 미시도. Day 14는 이 세 문제 순서로 우선 진행 후 기존 배정 순서 유지; 하루 2~3개 목표, 미완료는 이후 Day 이월. Day 16 복습 및 Day 17~18 실전 보호.
- [Day 13 복습 기록](solutions/day13/IMPLEMENTATION_REVIEW.md): 13/16 구현 완료(힌트·수정 포함), 독립 숙련 미검증. 다음 복습에서 반복 실패 항목 무힌트 재작성 및 미완료 3개 순환.

## 운영 규칙

- 새 채팅에서 `Day 11` 또는 `Day NN 시작`만 입력해도 CHAT_GUIDE.md, PROGRESS.md, 본 계획 우선 조회. 정답·미완료 대조 후 해당 Day 첫 문제만 제시. Day 01~10은 기록 유지. Day 번호는 채팅 단위.
- 신규 문제 최초 안내: 제목·직접 링크·난이도·기출 회차·권장 시간만. 유형, 문제 설명 요약, 풀이 힌트 사전 공개 금지. 사용자가 먼저 20~30분 원문을 이해하고 자신의 문제 해석과 구현 계획 제시. 해석 검토→자료구조/함수 설계→단계별 코드화→반례→직접 제출. 유형 설명은 사용자 접근 후에만.
- 대표 문제 90~120분 목표(이해 20~30분 포함), 필요 시 150분 내 추가 보완. 하루 2~3개, 3개일은 최대 4.5~6시간 풀이 + 40~60분 누적 구현 복습. 시간 부족 시 미완료 대표 우선 이월, 추가 후보 금지. 실제 정답과 학습 수준 구분, 모든 정답 보장 아님.
- 매일 신규·이월 문제 풀이 먼저, 마지막 40~60분 누적 구현 패턴 종합 복습(BFS·DFS 매일 기본 작성, 전체 패턴 짧은 회상, 당일 및 과거 실패 2~4개 재구현, 작은 반례). Day 16: 지금까지 정답 받은 BOJ·CodeTree 전부 빠른 흐름·핵심 개념 회상(문제당 2~4분), 어려웠던 2~3문제 집중 재구현(각 30~45분). 전체 재제출 의무 없음. 미완료 대표 보충은 복습 이후 가능.
- Day 17: 2026 상반기 대표 2개, 최대 4시간 실전 + 60~90분 누적 복습. Day 18: 2026 하반기 대표 2개, 최대 3시간(각 60~90분, 필요시 120분 이내) + 60~90분 최종 복습. 시험 컨디션 우선. 추가 문제는 대표 정답 및 복습 완료 후 최신 남은 문제부터 선택; 수면/복습 희생 금지.
- 실제 플랫폼 정답(사용자 보고), 독립 검증, 미시도·설계·핵심 구현·전체 구현 구분. 기존 GitHub 코드·리뷰·진도 기록 및 solved.ac 수동 갱신 링크 유지.

## Day별 배정

| Day | 날짜 | 범위 | 신규 대표 수 |
| --- | --- | --- | ---: |
| Day 11 | 2026-12-05 | 2022년 → 2023년 | 3 |
| Day 12 | 2026-12-06 | 2023년 / 코드트리 빵 복습 우선 | 3 + 이월 1 |
| Day 13 | 2026-12-07 | 2024년 | 3 |
| Day 14 | 2026-12-08 | 2024년 → 2025년 | 3 + 이월 3 후보 |
| Day 15 | 2026-12-09 | 2025년 | 2 |
| Day 16 | 2026-12-10 | 전체 복습·미완료 보충 | 0 |
| Day 17 | 2026-12-11 | 2026년 상반기 + 전체 복습 | 2 |
| Day 18 | 2026-12-12 | 2026년 하반기 + 전체 복습 | 2 |
| 시험 | 2026-12-13 | 시험 응시 | 0 |

## 문제별 배정 (유형 비공개)

### Day 11 — 2026-12-05

| 문제 | 난이도(기존 카탈로그) | 기출 회차 | 권장 시간 |
| --- | --- | --- | --- |
| [싸움땅](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/battle-ground/description) | L14 | 2022년 하반기 오전 1번 | 90~120분 |
| [코드트리 빵](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mon-bread/description) | L14 | 2022년 하반기 오후 1번 | 90~120분 |
| [포탑 부수기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/destroy-the-turret/description) | L15 | 2023년 상반기 오전 1번 | 90~120분 |

### Day 12 — 2026-12-06

- Day 11 마감 결정: 싸움땅·코드트리 빵 정답(사용자 보고), 포탑 부수기 미시도. Day 12는 코드트리 빵 복습(역방향 BFS, 거리 반환, 시간별 3단계, 동률 및 들여쓰기)부터 시작하고 포탑 부수기 우선 진행. 이후 기존 배정 순서 유지, 시간 부족 시 이후 Day 이월.
- 이월: [포탑 부수기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/destroy-the-turret/description) / L15(계획 기준) / 2023 상반기 오전 1번 / 90~120분. 아래 기존 3개는 유지하며 4개 전부 완료를 강제하지 않음.

| 문제 | 난이도(기존 카탈로그) | 기출 회차 | 권장 시간 |
| --- | --- | --- | --- |
| [메이즈 러너](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/maze-runner/description) | L13 | 2023년 상반기 오후 1번 | 90~120분 |
| [왕실의 기사 대결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/royal-knight-duel/description) | L13 | 2023년 하반기 오전 1번 | 90~120분 |
| [루돌프의 반란](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rudolph-rebellion/description) | L14 | 2023년 하반기 오후 1번 | 90~120분 |

### Day 13 — 2026-12-07

- Day 12 이월 왕실의 기사 대결(L13), 루돌프의 반란(L14) 우선. 아래 기존 배정은 유지하며 시간 부족 시 이월. 마지막에는 누적 구현 복습을 진행.

| 문제 | 난이도(기존 카탈로그) | 기출 회차 | 권장 시간 |
| --- | --- | --- | --- |
| [고대 문명 유적 탐사](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ancient-ruin-exploration/description) | L12 | 2024년 상반기 오전 1번 | 90~120분 |
| [마법의 숲 탐색](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/magical-forest-exploration/description) | L13 | 2024년 상반기 오후 1번 | 90~120분 |
| [미지의 공간 탈출](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/escape-unknown-space/description) | L14 | 2024년 하반기 오전 1번 | 90~120분 |

### Day 14 — 2026-12-08

- Day 13 이월 우선: 고대 문명 유적 탐사(해석 일부) → 마법의 숲 탐색 → 미지의 공간 탈출. 아래 기존 대표는 순서대로 유지하되 모두 당일 완료 강제하지 않음.

| 문제 | 난이도(기존 카탈로그) | 기출 회차 | 권장 시간 |
| --- | --- | --- | --- |
| [메두사와 전사들](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/medusa-and-warriors/description) | L15 | 2024년 하반기 오후 1번 | 90~120분 |
| [민트 초코 우유](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/mint-choco-milk/description) | L12 | 2025년 상반기 오전 1번 | 90~120분 |
| [미생물 연구](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/microbial-research/description) | L13 | 2025년 상반기 오후 1번 | 90~120분 |

### Day 15 — 2026-12-09

| 문제 | 난이도(기존 카탈로그) | 기출 회차 | 권장 시간 |
| --- | --- | --- | --- |
| [택배 하차](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/delivery-service/description) | L12 | 2025년 하반기 오전 1번 | 90~120분 |
| [AI 로봇청소기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ai-robot/description) | L13 | 2025년 하반기 오후 1번 | 90~120분 |

### Day 16 — 2026-12-10

누적 전체 복습 및 미완료 대표 문제 보충. 신규 추가 문제는 필수 아님.

### Day 17 — 2026-12-11

| 문제 | 난이도(기존 카탈로그) | 기출 회차 | 권장 시간 |
| --- | --- | --- | --- |
| [아기 바다거북의 대모험: 해저 화산 지대](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/a-little-sea-turtles-big-adventure/description) | L12 | 2026년 상반기 오전 1번 | 90~120분 |
| [아기 고래의 첫 항해](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baby-whale-first-voyage/description) | L12 | 2026년 상반기 오후 1번 | 90~120분 |

### Day 18 — 2026-12-12

| 문제 | 난이도(기존 카탈로그) | 기출 회차 | 권장 시간 |
| --- | --- | --- | --- |
| [수하물 컨베이어 벨트](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baggage-conveyor-belt/description) | L13 | 2026년 하반기 오전 1번 | 60~90분 |
| [호수의 물결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/wave-of-lake/description) | L13 | 2026년 하반기 오후 1번 | 60~90분 |

## 회차별 대표 및 추가 후보 관리표

| 회차 | 우선 대표 | 레벨 | 상태(12-08 기준) | 추가 후보 | 레벨 |
| --- | --- | --- | --- | --- | --- |
| 2022 상반기 오전 | [예술성](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/artistry/description) (2번) | L13 | 정답(사용자 보고) | [술래잡기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/hide-and-seek/description) (1번) | L15 |
| 2022 상반기 오후 | [나무박멸](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/tree-kill-all/description) (2번) | L12 | 정답(사용자 보고) | [꼬리잡기놀이](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/tail-catch-play/description) (1번) | L15 |
| 2022 하반기 오전 | [싸움땅](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/battle-ground/description) (1번) | L14 | 정답(사용자 보고) | [산타의 선물 공장](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/santa-gift-factory/description) (2번) | L17 |
| 2022 하반기 오후 | [코드트리 빵](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mon-bread/description) (1번) | L14 | 정답(사용자 보고) | [산타의 선물 공장 2](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/santa-gift-factory-2/description) (2번) | L16 |
| 2023 상반기 오전 | [포탑 부수기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/destroy-the-turret/description) (1번) | L15 | 정답(사용자 보고, Day 12) | [토끼와 경주](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rabit-and-race/description) (2번) | L15 |
| 2023 상반기 오후 | [메이즈 러너](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/maze-runner/description) (1번) | L13 | 정답(사용자 보고, Day 12) | [코드트리 채점기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-judger/description) (2번) | L16 |
| 2023 하반기 오전 | [왕실의 기사 대결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/royal-knight-duel/description) (1번) | L13 | 정답(사용자 보고, Day 13) | [코드트리 메신저](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-messenger/description) (2번) | L17 |
| 2023 하반기 오후 | [루돌프의 반란](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rudolph-rebellion/description) (1번) | L14 | 정답(사용자 보고, Day 13) | [코드트리 오마카세](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-omakase/description) (2번) | L18 |
| 2024 상반기 오전 | [고대 문명 유적 탐사](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ancient-ruin-exploration/description) (1번) | L12 | 해석 일부, Day 14 이월 | [코드트리 투어](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-tour/description) (2번) | L14 |
| 2024 상반기 오후 | [마법의 숲 탐색](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/magical-forest-exploration/description) (1번) | L13 | 미시도, Day 14 이후 이월 | [색깔 트리](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/color-tree/description) (2번) | L17 |
| 2024 하반기 오전 | [미지의 공간 탈출](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/escape-unknown-space/description) (1번) | L14 | 미시도, Day 14 이후 이월 | [코드트리 DB](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-db/description) (2번) | L19 |
| 2024 하반기 오후 | [메두사와 전사들](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/medusa-and-warriors/description) (1번) | L15 | 예정 | [코드트리 등산 게임](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mountain-climbing-games/description) (2번) | L18 |
| 2025 상반기 오전 | [민트 초코 우유](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/mint-choco-milk/description) (1번) | L12 | 예정 | [개구리의 여행](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/frog-journey/description) (2번) | L13 |
| 2025 상반기 오후 | [미생물 연구](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/microbial-research/description) (1번) | L13 | 예정 | [여왕 개미](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/queen-ant/description) (2번) | L13 |
| 2025 하반기 오전 | [택배 하차](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/delivery-service/description) (1번) | L12 | 예정 | [해적 선장 코디](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/pirate-captain-coddy/description) (2번) | L14 |
| 2025 하반기 오후 | [AI 로봇청소기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ai-robot/description) (1번) | L13 | 예정 | [가로등 설치](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/street-light-installation/description) (2번) | L15 |
| 2026 상반기 오전 | [아기 바다거북의 대모험: 해저 화산 지대](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/a-little-sea-turtles-big-adventure/description) (1번) | L12 | 예정 | [코디의 향수 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/perfume-workshop/description) (2번) | L13 |
| 2026 상반기 오후 | [아기 고래의 첫 항해](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baby-whale-first-voyage/description) (1번) | L12 | 예정 | [코디의 보석 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/jewel-workshop/description) (2번) | L13 |
| 2026 하반기 오전 | [수하물 컨베이어 벨트](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baggage-conveyor-belt/description) (1번) | L13 | 예정 | [코디의 퍼즐 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/cody-puzzle-workshop/description) (2번) | L13 |
| 2026 하반기 오후 | [호수의 물결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/wave-of-lake/description) (1번) | L13 | 예정 | [식량 보급](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/commissariat/description) (2번) | L13 |

- 추가 후보 20개: 대표 문제 정답과 복습이 우선. 시간 여유 시 2026→2025→2024→2023→2022 순으로, 해당 연도 내 레벨이 낮은 후보부터. 기존 Day 10 미시도 중 대표에 속하는 것은 신규 배정, 나머지는 추가 후보. 정답되지 않은 추가 후보는 시험 이후 보존.

## 이전 Day 07~10 배정 기록 (현행 아님)

### Day 07 — 2026-12-02 (BOJ 복습)

신규 문제 없음. 위 복습 세션을 적용.

### Day 08 — 2026-12-02 (BOJ)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [15684 사다리 조작](https://acmicpc.net/problem/15684) | Gold III | 2018년(대응 기준) | 60분 |
| 2 | [15685 드래곤 커브](https://acmicpc.net/problem/15685) | Gold III | 2018년(대응 기준) | 60분 |
| 3 | [16235 나무 재테크](https://acmicpc.net/problem/16235) | Gold III | 2018년(대응 기준) | 20~25분 |
| 4 | [16236 아기 상어](https://acmicpc.net/problem/16236) | Gold III | 2018년(대응 기준) | 20~25분 |
| 5 | [17142 연구소 3](https://acmicpc.net/problem/17142) | Gold III | 2019년(대응 기준) | 20~25분 |
| 6 | [17779 게리맨더링 2](https://acmicpc.net/problem/17779) | Gold III | 2019년(대응 기준) | 20~25분 |
| 7 | [20057 마법사 상어와 토네이도](https://acmicpc.net/problem/20057) | Gold III | 2020년(대응 기준) | 20~25분 |
| 8 | [20058 마법사 상어와 파이어스톰](https://acmicpc.net/problem/20058) | Gold III | 2020년(대응 기준) | 20~25분 |
| 9 | [23288 주사위 굴리기 2](https://acmicpc.net/problem/23288) | Gold III | 2021년(대응 기준) | 20~25분 |

### Day 09 — 2026-12-03 (BOJ)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [12100 2048 (Easy)](https://acmicpc.net/problem/12100) | Gold II | 2016년(대응 기준) | 60분 |
| 2 | [17822 원판 돌리기](https://acmicpc.net/problem/17822) | Gold II | 2019년(대응 기준) | 60분 |
| 3 | [17825 주사위 윷놀이](https://acmicpc.net/problem/17825) | Gold II | 2019년(대응 기준) | 20~25분 |
| 4 | [17837 새로운 게임 2](https://acmicpc.net/problem/17837) | Gold II | 2019년(대응 기준) | 20~25분 |
| 5 | [19236 청소년 상어](https://acmicpc.net/problem/19236) | Gold II | 2020년(대응 기준) | 20~25분 |
| 6 | [19237 어른 상어](https://acmicpc.net/problem/19237) | Gold II | 2020년(대응 기준) | 20~25분 |
| 7 | [19238 스타트 택시](https://acmicpc.net/problem/19238) | Gold II | 2020년(대응 기준) | 20~25분 |
| 8 | [20061 모노미노도미노 2](https://acmicpc.net/problem/20061) | Gold II | 2020년(대응 기준) | 20~25분 |
| 9 | [21609 상어 중학교](https://acmicpc.net/problem/21609) | Gold II | 2021년(대응 기준) | 20~25분 |

### Day 10 — 2026-12-04 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [나무박멸](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/tree-kill-all/description) | L12 | 2022년 | 90~120분 |
| 2 | [예술성](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/artistry/description) | L13 | 2022년 | 90~120분 |
| 3 | [싸움땅](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/battle-ground/description) | L14 | 2022년 | 30~45분 |
| 4 | [코드트리 빵](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mon-bread/description) | L14 | 2022년 | 30~45분 |
| 5 | [술래잡기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/hide-and-seek/description) | L15 | 2022년 | 30~45분 |

- 검증: 40개 고유 URL, 20회차에 2개씩, 대표 20개 중 정답 2개 제외 신규 18개 고유 URL. 추가 후보 20개 별도. 이전 BOJ 미해결 18개 및 과거 기록 보존.
