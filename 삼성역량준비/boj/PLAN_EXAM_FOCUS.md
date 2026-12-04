# 삼성코테 시험 대비 최종 집중 계획 — 2026-12-13

- 2026-12-02 수정: Day 07은 12-02의 짧은 기존 문제 복습 전용, 마감 뒤 같은 날 별도 채팅에서 Day 08 시작. Day 09는 12-03. 12-04 이후 CodeTree 일정은 이전 배정 유지. 시험 12-13.
- Day 06까지 BOJ 20/45 정답(사용자 보고), 잔여 25개 중 Gold II 이하 우선 18개(9개씩) 및 Gold I 이상 예비 7개(기존 계획 등급 기준). 기존 정답 재배정 없음. 이전 Day 07 추가 정답이 있으면 사용자 확인 후 조정. 전체 통합 85개(잠정 대응표) 및 이전 계획과 기록 보존.
- 신규 20개 희망이었으나 기존 45문제 범위에서 Gold I 이상을 모두 제외하면 18개만 남으므로 9개씩 배정. 외부 문제를 임의 추가하지 않음. 기존 계획 등급으로 분류했고 현재 solved.ac 개별 티어 확인은 제한됨. 안내 시 재확인하며 Gold I 이상은 제외. 유형·태그·자료구조·힌트 사전 공개 금지.
- CodeTree 12-04~10 2022→2023→2024→2025년 32개, 12-11~12 2026 상/하반기 각 4개 및 전체 복습. 시험일 신규 학습 없음. 기존 코드트리 Day 1~5 및 BOJ 완료 기록 보존.

- 2026-12-03 추가 결정: Day 09 마지막 두 문제는 기존 미해결 후보 중 최근 기출인 23288(2021 하반기)·21609(2021 상반기), Gold I 이상 제외 조건 유지. 이후 미해결 BOJ는 시험 후 진행. Day 10부터 기존 CodeTree 배정만 진행하며 아래 과거 배정표와 완료 기록 보존.

- 2026-12-04 마감 결정: Day 09는 5문제 정답으로 종료(BOJ 누적 27/45, 사용자 보고). 21609는 시간 관계로 미시도, 잔여 18개 모두 시험 이후 학습 대상으로 보존. Day 10은 새 채팅에서 기존 CodeTree 2025년 배정으로 시작. 기존 CodeTree Day 1~5 기록 및 Day 10~18 배정 유지.

- 2026-12-04 Day 10 사용자 결정: 2022→2023→2024→2025→2026년 순서로 변경. Day 10~16은 연도 내 기존 계획 레벨 오름차순(동일 레벨 기존 순서 유지), 32문제 및 일별 수량 유지. Day 17~18 2026년 일정과 기존 정답·과거 학습 기록 보존. 앞선 2025년 시작 결정은 이 변경으로 대체.

## 학습 진행

### Day 07 복습 전용 (12-02)
- 55분 권장: 기존 20개 풀이 흐름 10분, DFS 함수 역할/인자/호출 15분, 종료/return 10분, 선택·복원/visited 10분, 핵심 재귀 코드 독립 재작성 10분. 이전 정답 14501·14888·14889·15686·14500·14502·15683 등을 개념 예시로 사용. 모든 문제 재제출 없음.
- 사용자에게 먼저 함수의 의미, 종료 조건, 반환 여부, 상태 변경/복원 질문; 작은 일반 예제/빈칸, 스택 손 추적, 직접 작성 후 피드백. 당일 숙련도 및 약점 기록. 신규 문제 유형 공개 금지 규칙은 유지.
- 복습 종료 시 Day 07 요약 및 solved.ac 갱신 링크 제공. 실제 학습 전 완료 처리 금지. 같은 날짜라도 별도 Day 08 채팅 시작.

### Day 08~09 신규 문제 학습
- 9개씩 우선 후보 유지. Day 08부터 문제 원문 이해에 각 20~30분 확보하고, 대표 2개는 총 60~110분 공동 완성 목표, 나머지는 이해·설계 중심 30~45분 이상. 마감 복습 30~45분. 기존 5시간 내외 예산으로 전량 구현은 어렵고 실제 진도에 따라 문제 수를 줄이거나 이월. 아래 표의 시간은 기존 계획값이며 본 규칙이 우선.
- 최초 안내: 번호/제목/링크/확인 난이도/기출 연도/권장 시간만. 문제 요약·유형·접근 힌트 미공개. 사용자가 20~30분 원문을 읽고 요구사항·입출력·조건·예제를 이해한 뒤 자신의 말로 해석 및 구현 방법을 제시한다. 해석이 정확한지 먼저 확인하고 질문·반례로 교정 후 자료구조·알고리즘 비교 및 함수 역할·인자·return·상태 관리, 의사코드→코드 단계별 구현. DFS 강제 금지.
- 매 문제 직후 3~5분 핵심 구조 복기(문제 시간에 포함), 당일 30~45분 전반 복습 및 핵심 함수 재작성. 사용자가 직접 작성·실행·제출하고 플랫폼 규칙 준수. 제출 정답(사용자 보고)과 독립 검증/설계/구현/숙련도 구분.

### CodeTree 실전
- 기존 일정과 시간 운영 유지: 12-04~10 대표 2개 90~120분씩, 나머지 2~3개 30~45분 구조·구현 및 가능한 만큼 제출. 12-11 대표 2개 4시간 모의 + 2개 설계 + 복습 60~90분, 12-12 대표 2개 각 60~90분 + 2개 설계 + 복습 90분. 수면과 시험 직전 복습 우선.
- Day 종료 GitHub 정답 코드 및 학습 요약, 숙련도와 진도 기록, 커밋 확인 및 solved.ac 수동 갱신 링크 제공. 미완료 예비·미학습은 시험 이후 유지.

## 일별 배정

| Day | 날짜 | 플랫폼 | 신규 문제 수 | 범위(계획값) |
| --- | --- | --- | ---: | --- |
| Day 07 | 2026-12-02 | BOJ 복습 | 0 | 기존 20문제 구조 복습 |
| Day 08 | 2026-12-02 | BOJ | 9 | Gold III |
| Day 09 | 2026-12-03 | BOJ | 9 | Gold II |
| Day 10 | 2026-12-04 | CodeTree | 5 | 2022년 |
| Day 11 | 2026-12-05 | CodeTree | 5 | 2022년 → 2023년 |
| Day 12 | 2026-12-06 | CodeTree | 5 | 2023년 |
| Day 13 | 2026-12-07 | CodeTree | 5 | 2023년 → 2024년 |
| Day 14 | 2026-12-08 | CodeTree | 4 | 2024년 |
| Day 15 | 2026-12-09 | CodeTree | 4 | 2025년 |
| Day 16 | 2026-12-10 | CodeTree | 4 | 2025년 |
| Day 17 | 2026-12-11 | CodeTree | 4 | 2026 상반기 |
| Day 18 | 2026-12-12 | CodeTree | 4 | 2026 하반기 |
| 시험 | 2026-12-13 | - | 0 | 시험 |

## 문제별 배정 (유형 비공개)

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

### Day 11 — 2026-12-05 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [꼬리잡기놀이](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/tail-catch-play/description) | L15 | 2022년 | 90~120분 |
| 2 | [산타의 선물 공장 2](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/santa-gift-factory-2/description) | L16 | 2022년 | 90~120분 |
| 3 | [산타의 선물 공장](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/santa-gift-factory/description) | L17 | 2022년 | 30~45분 |
| 4 | [메이즈 러너](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/maze-runner/description) | L13 | 2023년 | 30~45분 |
| 5 | [왕실의 기사 대결](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/royal-knight-duel/description) | L13 | 2023년 | 30~45분 |

### Day 12 — 2026-12-06 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [루돌프의 반란](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rudolph-rebellion/description) | L14 | 2023년 | 90~120분 |
| 2 | [포탑 부수기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/destroy-the-turret/description) | L15 | 2023년 | 90~120분 |
| 3 | [토끼와 경주](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/rabit-and-race/description) | L15 | 2023년 | 30~45분 |
| 4 | [코드트리 채점기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-judger/description) | L16 | 2023년 | 30~45분 |
| 5 | [코드트리 메신저](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-messenger/description) | L17 | 2023년 | 30~45분 |

### Day 13 — 2026-12-07 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [코드트리 오마카세](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-omakase/description) | L18 | 2023년 | 90~120분 |
| 2 | [고대 문명 유적 탐사](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ancient-ruin-exploration/description) | L12 | 2024년 | 90~120분 |
| 3 | [마법의 숲 탐색](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/magical-forest-exploration/description) | L13 | 2024년 | 30~45분 |
| 4 | [코드트리 투어](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-tour/description) | L14 | 2024년 | 30~45분 |
| 5 | [미지의 공간 탈출](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/escape-unknown-space/description) | L14 | 2024년 | 30~45분 |

### Day 14 — 2026-12-08 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [메두사와 전사들](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/medusa-and-warriors/description) | L15 | 2024년 | 90~120분 |
| 2 | [색깔 트리](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/color-tree/description) | L17 | 2024년 | 90~120분 |
| 3 | [코드트리 등산 게임](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-mountain-climbing-games/description) | L18 | 2024년 | 30~45분 |
| 4 | [코드트리 DB](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/codetree-db/description) | L19 | 2024년 | 30~45분 |

### Day 15 — 2026-12-09 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [택배 하차](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/delivery-service/description) | L12 | 2025년 | 90~120분 |
| 2 | [민트 초코 우유](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/mint-choco-milk/description) | L12 | 2025년 | 90~120분 |
| 3 | [AI 로봇청소기](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/ai-robot/description) | L13 | 2025년 | 30~45분 |
| 4 | [개구리의 여행](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/frog-journey/description) | L13 | 2025년 | 30~45분 |

### Day 16 — 2026-12-10 (CodeTree)

| 순서 | 문제 | 난이도(계획) | 기출 연도/회차 | 권장 시간 |
| --- | --- | --- | --- | --- |
| 1 | [미생물 연구](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/microbial-research/description) | L13 | 2025년 | 90~120분 |
| 2 | [여왕 개미](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/queen-ant/description) | L13 | 2025년 | 90~120분 |
| 3 | [해적 선장 코디](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/pirate-captain-coddy/description) | L14 | 2025년 | 30~45분 |
| 4 | [가로등 설치](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/street-light-installation/description) | L15 | 2025년 | 30~45분 |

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


## 예비 문제 — Gold I 이상, 시험 후 학습

| 문제 | 난이도(계획) | 기출 연도/회차 |
| --- | --- | --- |
| [5373 큐빙](https://acmicpc.net/problem/5373) | Gold I | 미확인 |
| [21611 마법사 상어와 블리자드](https://acmicpc.net/problem/21611) | Gold I | 2021년(대응 기준) |
| [23289 온풍기 안녕!](https://acmicpc.net/problem/23289) | Gold I | 2021년(대응 기준) |
| [23290 마법사 상어와 복제](https://acmicpc.net/problem/23290) | Gold I | 2021년(대응 기준) |
| [23291 어항 정리](https://acmicpc.net/problem/23291) | Gold I | 2021년(대응 기준) |

| [13460 구슬 탈출 2](https://acmicpc.net/problem/13460) | Gold I | 2015년(대응 기준) |
| [17143 낚시왕](https://acmicpc.net/problem/17143) | Gold I | 2019년(대응 기준) |

- 배정 검증: BOJ 우선 18개 + 예비 7개 + CodeTree 40개 = 잔여 65개. 정답 20개 유지. 실제 학습·정답은 별도.
