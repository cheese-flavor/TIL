# 삼성코테 시험 대비 최종 집중 계획 — 2026-12-13

- 적용: 2026-12-01 Day 07 재시작 ~ 12-12 Day 18. 12-13 시험일 제외. 12-01 변경 이전 기록은 Git 이력 및 [이전 시험 계획](PLAN_EXAM_20261213.md), [통합 21일 계획](PLAN_COMBINED_21D.md)으로 보존.
- [진도](PROGRESS.md) Day 06 마감 기준 BOJ 20/45 정답(사용자 보고); 15684·15685 이월. Day 07 채팅을 다시 시작하되 정답·기록 삭제/초기화 금지. 기존 정답 20개는 신규 배정 제외. 이전 Day 07에서 실제로 추가 정답한 문제가 있으면 사용자 보고 후 반영 및 제외.
- BOJ 잔여 25개 + CodeTree 잔여 40개(기존 통합 카탈로그의 대응 추정 기준) = 65개 우선 학습 대상. 전체 URL 고유 65개. 기존 완료 기록 및 과거 CodeTree Day 1~5 보존. 공식 플랫폼 간 1:1 대응표 미확인.
- 12-01~03 BOJ 25개 전부 구조 학습 후보(8/8/9). 이월 15684·15685 먼저, 이후 기존 계획 난도 순. 12-04부터 BOJ 정답 수와 무관하게 CodeTree로 전환. BOJ 전량 정답 및 3일 내 완전 숙달을 보장하지 않음.
- 12-04~10 CodeTree 2025→2024→2023→2022년 32개(연도 내 기존 레벨 오름차순). 12-11~12 2026 상반기 4개/하반기 4개 배정. 마지막 이틀은 각각 대표 2개 실전 풀이 + 나머지 2개 설계·핵심 구현(시간 여유 시 완성) 및 전체 복습. 토요일은 수면 우선.
- 문제/난도/연도는 기존 통합 계획 카탈로그 기반 잠정값이며 실시간 재검증한 값 아님. 당일 공개 원문·solved.ac 티어 확인, 미확인 표기. 기출 연도와 등록일 구분. CodeTree 기출 기반 변형 문제. 최초 안내 시 유형·태그·접근 힌트 비공개.

## 학습 진행

1. 문제 번호/제목/직접 링크/확인 난이도/기출 연도/권장 시간만 먼저 안내. 사용자가 먼저 해결 흐름(어떤 상태를 저장할지, 어떤 순서로 처리할지, 종료/결과 조건)을 자연어 또는 의사코드로 제시. 5~15분 권장; 무의미한 장시간 고민 방지.
2. ChatGPT는 사용자 설계에서 맞는 부분·누락·반례·비용을 검토하고, 자료구조와 알고리즘 후보를 비교하여 선택 이유를 설명. 문제에 DFS를 강제하지 않음. 설계가 막히면 작은 예제로 손 추적.
3. 자연어→상태/자료구조→함수 역할/인자/반환→의사코드→단계별 Python 코드(사용자가 핵심 작성)→예제/반례. DFS/백트래킹에서는 호출 의미, base case, return vs return True/False, 성공 전파, 선택/복원, visited의 생명주기, start vs depth, 가지치기, 복잡도를 반복. BFS/큐, 격자/방향, 복사와 동시 갱신, 정렬/우선순위 등은 해당 문제에 맞게 비교. 완성 예제는 학습 목적과 해당 플랫폼 규칙에 맞춰 제공.
4. BOJ 대표 2개/일: 60~75분씩 공동 설계·핵심 코드·완성 목표. 나머지 6~7개: 20~30분씩 사용자 접근→구조 검토→의사코드 및 핵심 함수→설명/간단 검증. 모든 문제 전체 코드 정답 강제 아님; 여유 시 완성. Day 07이 늦게 시작되면 수면 희생하지 말고 남은 항목을 12-02~03에 재배분/미시도로 기록.
5. CodeTree 12-04~10: 연도 우선, 대표 2개는 90~120분/문제 실전 구현(독립 45~60분 후 필요시 도움); 나머지 2~3개 30~45분/문제 설계·핵심 구현 및 여유 시 전체 제출. 최대한 정답을 목표로 하되 총 5~7시간 내 조정. 미완료 시 2026 일정/복습 시간을 침해하지 않음.
6. 매 문제 종료 3~5분 코드 없이 핵심 흐름/선택 이유/실수/적용 조건 설명. 매일 시작 10~15분 직전 개념 빈칸 또는 손 추적, 마감 30~45분 당일 전 문제 복기, 핵심 함수 1~2개 재작성. 이미 정답한 문제는 신규 문제로 재배정하지 않으며 필요시 짧은 개념 예시만 사용.
7. 12-11 금: 2026 상반기 4개(대표 2개 최대 4시간 모의 + 나머지 2개 20~30분 설계 + 복습 60~90분). 12-12 토: 2026 하반기 4개(대표 2개 각 60~90분 + 나머지 2개 20~30분 설계 + 복습 90분). 여유 있을 때만 추가 구현, 무리한 4문제 완전 풀이 강제 금지.
8. 사용자 본인이 플랫폼 규칙을 준수하여 직접 코드를 작성·실행·제출. 정답(사용자 보고)/독립 검증 구분. 학습 상태 미시도·설계 검토·핵심 구현·전체 구현·정답, 숙련도 미이해·설명 가능·힌트 후 재구현·독립 재구현 별도 기록. 정답 코드/리뷰와 Day 복습 요약 GitHub 기록, 커밋 확인 및 solved.ac 수동 갱신 링크 유지.

## 일별 배정

| Day | 날짜 | 플랫폼 | 문제 수 | 범위(계획값) |
| --- | --- | --- | ---: | --- |
| Day 07 | 2026-12-01 | BOJ | 8 | Gold III |
| Day 08 | 2026-12-02 | BOJ | 8 | Gold III → Gold II |
| Day 09 | 2026-12-03 | BOJ | 9 | Gold II → Gold I |
| Day 10 | 2026-12-04 | CodeTree | 5 | 2025년 |
| Day 11 | 2026-12-05 | CodeTree | 5 | 2025년 → 2024년 |
| Day 12 | 2026-12-06 | CodeTree | 5 | 2024년 |
| Day 13 | 2026-12-07 | CodeTree | 5 | 2024년 → 2023년 |
| Day 14 | 2026-12-08 | CodeTree | 4 | 2023년 |
| Day 15 | 2026-12-09 | CodeTree | 4 | 2022년 |
| Day 16 | 2026-12-10 | CodeTree | 4 | 2022년 |
| Day 17 | 2026-12-11 | CodeTree | 4 | 2026 상반기 |
| Day 18 | 2026-12-12 | CodeTree | 4 | 2026 하반기 |
| 시험 | 2026-12-13 | - | 0 | 시험 |

## 문제별 배정 (유형 비공개)

### Day 07 — 2026-12-01 (BOJ)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [15684 사다리 조작](https://acmicpc.net/problem/15684) | Gold III | 2018년(대응 기준) | 60~75분 |
| 2 | [15685 드래곤 커브](https://acmicpc.net/problem/15685) | Gold III | 2018년(대응 기준) | 60~75분 |
| 3 | [16235 나무 재테크](https://acmicpc.net/problem/16235) | Gold III | 2018년(대응 기준) | 20~30분 |
| 4 | [16236 아기 상어](https://acmicpc.net/problem/16236) | Gold III | 2018년(대응 기준) | 20~30분 |
| 5 | [17142 연구소 3](https://acmicpc.net/problem/17142) | Gold III | 2019년(대응 기준) | 20~30분 |
| 6 | [17779 게리맨더링 2](https://acmicpc.net/problem/17779) | Gold III | 2019년(대응 기준) | 20~30분 |
| 7 | [20057 마법사 상어와 토네이도](https://acmicpc.net/problem/20057) | Gold III | 2020년(대응 기준) | 20~30분 |
| 8 | [20058 마법사 상어와 파이어스톰](https://acmicpc.net/problem/20058) | Gold III | 2020년(대응 기준) | 20~30분 |

### Day 08 — 2026-12-02 (BOJ)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [23288 주사위 굴리기 2](https://acmicpc.net/problem/23288) | Gold III | 2021년(대응 기준) | 60~75분 |
| 2 | [12100 2048 (Easy)](https://acmicpc.net/problem/12100) | Gold II | 2016년(대응 기준) | 60~75분 |
| 3 | [17822 원판 돌리기](https://acmicpc.net/problem/17822) | Gold II | 2019년(대응 기준) | 20~30분 |
| 4 | [17825 주사위 윷놀이](https://acmicpc.net/problem/17825) | Gold II | 2019년(대응 기준) | 20~30분 |
| 5 | [17837 새로운 게임 2](https://acmicpc.net/problem/17837) | Gold II | 2019년(대응 기준) | 20~30분 |
| 6 | [19236 청소년 상어](https://acmicpc.net/problem/19236) | Gold II | 2020년(대응 기준) | 20~30분 |
| 7 | [19237 어른 상어](https://acmicpc.net/problem/19237) | Gold II | 2020년(대응 기준) | 20~30분 |
| 8 | [19238 스타트 택시](https://acmicpc.net/problem/19238) | Gold II | 2020년(대응 기준) | 20~30분 |

### Day 09 — 2026-12-03 (BOJ)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [20061 모노미노도미노 2](https://acmicpc.net/problem/20061) | Gold II | 2020년(대응 기준) | 60~75분 |
| 2 | [21609 상어 중학교](https://acmicpc.net/problem/21609) | Gold II | 2021년(대응 기준) | 60~75분 |
| 3 | [5373 큐빙](https://acmicpc.net/problem/5373) | Gold I | 미확인 | 20~30분 |
| 4 | [13460 구슬 탈출 2](https://acmicpc.net/problem/13460) | Gold I | 2015년(대응 기준) | 20~30분 |
| 5 | [17143 낚시왕](https://acmicpc.net/problem/17143) | Gold I | 2019년(대응 기준) | 20~30분 |
| 6 | [21611 마법사 상어와 블리자드](https://acmicpc.net/problem/21611) | Gold I | 2021년(대응 기준) | 20~30분 |
| 7 | [23289 온풍기 안녕!](https://acmicpc.net/problem/23289) | Gold I | 2021년(대응 기준) | 20~30분 |
| 8 | [23290 마법사 상어와 복제](https://acmicpc.net/problem/23290) | Gold I | 2021년(대응 기준) | 20~30분 |
| 9 | [23291 어항 정리](https://acmicpc.net/problem/23291) | Gold I | 2021년(대응 기준) | 20~30분 |

### Day 10 — 2026-12-04 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [택배 하차](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/delivery-service/description) | L12 | 2025년 | 90~120분 |
| 2 | [민트 초코 우유](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/mint-choco-milk/description) | L12 | 2025년 | 90~120분 |
| 3 | [AI 로봇청소기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ai-robot/description) | L13 | 2025년 | 30~45분 |
| 4 | [개구리의 여행](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/frog-journey/description) | L13 | 2025년 | 30~45분 |
| 5 | [미생물 연구](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/microbial-research/description) | L13 | 2025년 | 30~45분 |

### Day 11 — 2026-12-05 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [여왕 개미](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/queen-ant/description) | L13 | 2025년 | 90~120분 |
| 2 | [해적 선장 코디](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/pirate-captain-coddy/description) | L14 | 2025년 | 90~120분 |
| 3 | [가로등 설치](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/street-light-installation/description) | L15 | 2025년 | 30~45분 |
| 4 | [고대 문명 유적 탐사](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ancient-ruin-exploration/description) | L12 | 2024년 | 30~45분 |
| 5 | [마법의 숲 탐색](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/magical-forest-exploration/description) | L13 | 2024년 | 30~45분 |

### Day 12 — 2026-12-06 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [코드트리 투어](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-tour/description) | L14 | 2024년 | 90~120분 |
| 2 | [미지의 공간 탈출](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/escape-unknown-space/description) | L14 | 2024년 | 90~120분 |
| 3 | [메두사와 전사들](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/medusa-and-warriors/description) | L15 | 2024년 | 30~45분 |
| 4 | [색깔 트리](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/color-tree/description) | L17 | 2024년 | 30~45분 |
| 5 | [코드트리 등산 게임](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mountain-climbing-games/description) | L18 | 2024년 | 30~45분 |

### Day 13 — 2026-12-07 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [코드트리 DB](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-db/description) | L19 | 2024년 | 90~120분 |
| 2 | [메이즈 러너](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/maze-runner/description) | L13 | 2023년 | 90~120분 |
| 3 | [왕실의 기사 대결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/royal-knight-duel/description) | L13 | 2023년 | 30~45분 |
| 4 | [루돌프의 반란](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rudolph-rebellion/description) | L14 | 2023년 | 30~45분 |
| 5 | [포탑 부수기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/destroy-the-turret/description) | L15 | 2023년 | 30~45분 |

### Day 14 — 2026-12-08 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [토끼와 경주](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rabit-and-race/description) | L15 | 2023년 | 90~120분 |
| 2 | [코드트리 채점기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-judger/description) | L16 | 2023년 | 90~120분 |
| 3 | [코드트리 메신저](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-messenger/description) | L17 | 2023년 | 30~45분 |
| 4 | [코드트리 오마카세](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-omakase/description) | L18 | 2023년 | 30~45분 |

### Day 15 — 2026-12-09 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [나무박멸](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/tree-kill-all/description) | L12 | 2022년 | 90~120분 |
| 2 | [예술성](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/artistry/description) | L13 | 2022년 | 90~120분 |
| 3 | [싸움땅](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/battle-ground/description) | L14 | 2022년 | 30~45분 |
| 4 | [코드트리 빵](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mon-bread/description) | L14 | 2022년 | 30~45분 |

### Day 16 — 2026-12-10 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [술래잡기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/hide-and-seek/description) | L15 | 2022년 | 90~120분 |
| 2 | [꼬리잡기놀이](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/tail-catch-play/description) | L15 | 2022년 | 90~120분 |
| 3 | [산타의 선물 공장 2](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/santa-gift-factory-2/description) | L16 | 2022년 | 30~45분 |
| 4 | [산타의 선물 공장](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/santa-gift-factory/description) | L17 | 2022년 | 30~45분 |

### Day 17 — 2026-12-11 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [아기 바다거북의 대모험: 해저 화산 지대](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/a-little-sea-turtles-big-adventure/description) | L12 | 2026년 상반기(기존 목록) | 120분 |
| 2 | [코디의 향수 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/perfume-workshop/description) | L13 | 2026년 상반기(기존 목록) | 120분 |
| 3 | [아기 고래의 첫 항해](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baby-whale-first-voyage/description) | L12 | 2026년 상반기(기존 목록) | 20~30분 |
| 4 | [코디의 보석 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/jewel-workshop/description) | L13 | 2026년 상반기(기존 목록) | 20~30분 |

### Day 18 — 2026-12-12 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [수하물 컨베이어 벨트](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/baggage-conveyor-belt/description) | L13 | 2026년 하반기(기존 목록) | 60~90분 |
| 2 | [코디의 퍼즐 공방](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/cody-puzzle-workshop/description) | L13 | 2026년 하반기(기존 목록) | 60~90분 |
| 3 | [호수의 물결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/wave-of-lake/description) | L13 | 2026년 하반기(기존 목록) | 20~30분 |
| 4 | [식량 보급](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/commissariat/description) | L13 | 2026년 하반기(기존 목록) | 20~30분 |

## 종료 및 이월

- Day별 새 채팅에서 CHAT_GUIDE.md, PROGRESS.md, 본 계획 확인. Day 07은 사용자 요청에 따른 채팅 재시작; 실제 채점 기록 삭제 아님.
- 미완료 문제는 미시도/부분 구현/설계 검토로 남기고 시험 후 이어가기. 12-04 전환과 12-11~12 복습 고정.
- 배정 검증: BOJ 25개(20개 정답 제외), CodeTree 32개(2022~25) + 8개(2026), 총 65개 고유 URL. 실제 학습 완료/정답 수는 별도.
