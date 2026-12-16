# 브론즈 전수 학습 커리큘럼

## 현행 전수 학습 기준 (2026-12-17 개편)

- 1차: solved.ac B5~B1, 온라인 저지 BOJ, 채점 가능 ON, 레이팅 획득 가능 ON. 배정 시 안 푼 문제 필터 적용.
- 2차: 채점 가능·레이팅 미획득 문제를 별도 목록으로 전수 학습. 채점 불가 문제는 제외/재확인 목록.
- B5→B4→B3→B2→B1 순서 유지. 각 레벨 1차 대상 완료 확인 후 다음 단계, 1차 전체 완료 후 2차 진행. Python 제한 및 보류 별도 관리.
- 일일 목표: B5 24, B4 24, B3 20, B2 16, B1 12 (잠정; 기존 목표의 두 배 기준, B5는 DAY008 12개 기준). 실제 난이도·1~2시간 학습에 맞춰 조정.
- 화면 3,289건은 전체 OJ 선택의 미해결 건수, BOJ 전용 건수 아님. 레벨별 BOJ 미해결 N5~N1 확보 후 기간 산출: ceil(N5/24)+ceil(N4/24)+ceil(N3/20)+ceil(N2/16)+ceil(N1/12).
- solved.ac 레이팅 획득 가능은 실제 AC 레이팅 상승 보장 아님. 공식: https://solved.ac/help/stats/ac-rating
- 모집단 고정 시 solved.ac ID, BOJ 원본 번호, 제목, 난이도, 채점 가능, 레이팅 획득 가능, 기해결, Python 지원, 기준일 별도 저장. BOJ ID 및 통합 solved.ac ID 대조. 기존 problem_list.csv는 학습 이력 보존.
- DAY003~007 복구 결과 재출제 제외. 10699 보류. 1809 Golfscript 정답 별도 집계. DAY009 24개 기존 배정은 새 필터 및 기해결 여부 검증 후 확정, 불일치 교체.
- 알고리즘 태그/유형 사전 공개 금지. 사용자 정답 확인 후 코드·리뷰·진도 동기화.

## 이전 기준 (이력 보존; 상단 현행 기준 우선)

## 현행 배정 기준 (2026-11-30 개편)

- DAY005부터 난이도별 전수 완료형: Bronze V → IV → III → II → I.
- DAY001~004 기존 풀이 기록 보존. DAY004에서 해결한 Bronze V 5문제(2744, 2753, 3003, 4101, 4999)는 재출제 제외. 상위 난이도 미착수 초안은 해당 단계로 이월.
- 하루 1~2시간, 동일 난이도 내 무작위 혼합, 유형 미공개. 실제 시간에 따라 분량 조정.
- BOJ 원본 ID 및 현재 solved.ac 레벨, 계정 기해결 여부, Python 제출 가능 여부를 확인해 출제. 기해결은 제외, 제한 문제 별도 관리.
- 각 난이도의 해결 가능한 대상 전수 완료 확인 후 다음 단계로 진입.

| 단계 | 일일 권장 목표 |
|---|---:|
| Bronze V | 24 (DAY009부터) |
| Bronze IV | 12 |
| Bronze III | 10 |
| Bronze II | 8 |
| Bronze I | 6 |

### Bronze V 시작 기준

- 사용자 제공 solved.ac 업적 화면: 42/212 (19.81%), 잔여 170문제.
- 화면에 DAY004 정답이 포함되었는지 미확인. 중복 차감하지 않으며, 최신 업적 및 실제 미해결 ID로 확인.
- 170문제가 모두 대상이면 DAY005~015 각 15문제, DAY016 5문제(총 12회) 예상.
- 전체 미해결 ID와 업적 집계 범위/BOJ·Python 대상 일치 여부 미검증. 회차별 ID 확정은 목록 확보 후 진행.
- 아래 이전 혼합형 배정은 이력 보존용. DAY005 이후 신규 출제 기준으로 사용하지 않음.
- 기존 혼합형 자동 배정 도구는 현행 방식 수정 및 검증 전 사용 중단.

## 이전 혼합형 배정 기준 (이력 보존)

| 회차 | B5 | B4 | B3 | B2 | B1 | 합계 |
|---|---:|---:|---:|---:|---:|---:|
| DAY001~005 | 5 | 4 | 3 | 2 | 1 | 15 |
| DAY006~010 | 4 | 4 | 3 | 2 | 2 | 15 |
| DAY011~020 | 3 | 3 | 3 | 3 | 2 | 14 |
| DAY021 이후 | 3 | 3 | 2 | 2 | 2 | 12 |

- 초기 20회 목표 290문제, 난이도 소진 시 남은 문제로 재배정.
- 전체 목록 확보 시 BOJ 원본 ID 기준 중복 제거 및 출처 검증.
- 검증된 목록과 기존 배정·정답 기록을 대조하고 난이도별 고정 시드 20261128로 혼합 배정.
- 기해결 문제는 별도 표시 및 복습 여부 결정, Python 제한 문제는 별도 상태로 관리.
- 새 문제/난이도 변경은 기준 목록과 분리. 미해결은 기존 번호 유지, 후속 회차 이월 표기.
- 알고리즘 태그·유형은 사전 공개하지 않음.

## 이전 초기 배정 (기존 계획 보존)

DAY001~002는 각각 15문제 학습 완료(사용자 정답 확인). DAY003~005는 잠정 배정이며 모든 난이도는 기존 계획값으로 최신 확인 전임.

| 회차 | B5 | B4 | B3 | B2 | B1 | 상태 |
|---|---|---|---|---|---|---|
| DAY001 | [1000](https://acmicpc.net/problem/1000), [1001](https://acmicpc.net/problem/1001), [1271](https://acmicpc.net/problem/1271), [1330](https://acmicpc.net/problem/1330), [2420](https://acmicpc.net/problem/2420) | [10039](https://acmicpc.net/problem/10039), [2845](https://acmicpc.net/problem/2845), [10797](https://acmicpc.net/problem/10797), [11365](https://acmicpc.net/problem/11365) | [1085](https://acmicpc.net/problem/1085), [1267](https://acmicpc.net/problem/1267), [1547](https://acmicpc.net/problem/1547) | [1075](https://acmicpc.net/problem/1075), [1100](https://acmicpc.net/problem/1100) | [1032](https://acmicpc.net/problem/1032) | 완료 (15/15) |
| DAY002 | [1008](https://acmicpc.net/problem/1008), [2338](https://acmicpc.net/problem/2338), [2438](https://acmicpc.net/problem/2438), [2475](https://acmicpc.net/problem/2475), [2743](https://acmicpc.net/problem/2743) | [13866](https://acmicpc.net/problem/13866), [19698](https://acmicpc.net/problem/19698), [31403](https://acmicpc.net/problem/31403), [25628](https://acmicpc.net/problem/25628) | [1284](https://acmicpc.net/problem/1284), [1598](https://acmicpc.net/problem/1598), [2010](https://acmicpc.net/problem/2010) | [1076](https://acmicpc.net/problem/1076), [1152](https://acmicpc.net/problem/1152) | [1037](https://acmicpc.net/problem/1037) | 완료 (15/15) |
| DAY003 | [2557](https://acmicpc.net/problem/2557), [2558](https://acmicpc.net/problem/2558), [2739](https://acmicpc.net/problem/2739), [2741](https://acmicpc.net/problem/2741), [2742](https://acmicpc.net/problem/2742) | [13752](https://acmicpc.net/problem/13752), [10768](https://acmicpc.net/problem/10768), [11943](https://acmicpc.net/problem/11943), [14924](https://acmicpc.net/problem/14924) | [1247](https://acmicpc.net/problem/1247), [1703](https://acmicpc.net/problem/1703), [2441](https://acmicpc.net/problem/2441) | [1159](https://acmicpc.net/problem/1159), [1173](https://acmicpc.net/problem/1173) | [1110](https://acmicpc.net/problem/1110) | 잠정 |
| DAY004 | [2744](https://acmicpc.net/problem/2744), [2753](https://acmicpc.net/problem/2753), [3003](https://acmicpc.net/problem/3003), [4101](https://acmicpc.net/problem/4101), [4999](https://acmicpc.net/problem/4999) | [11282](https://acmicpc.net/problem/11282), [11283](https://acmicpc.net/problem/11283), [15700](https://acmicpc.net/problem/15700), [27110](https://acmicpc.net/problem/27110) | [2455](https://acmicpc.net/problem/2455), [2476](https://acmicpc.net/problem/2476), [2490](https://acmicpc.net/problem/2490) | [1212](https://acmicpc.net/problem/1212), [1225](https://acmicpc.net/problem/1225) | [1145](https://acmicpc.net/problem/1145) | 잠정 |
| DAY005 | [5522](https://acmicpc.net/problem/5522), [5717](https://acmicpc.net/problem/5717), [8393](https://acmicpc.net/problem/8393), [9086](https://acmicpc.net/problem/9086), [9498](https://acmicpc.net/problem/9498) | [31867](https://acmicpc.net/problem/31867), [28352](https://acmicpc.net/problem/28352), [5575](https://acmicpc.net/problem/5575), [29807](https://acmicpc.net/problem/29807) | [2501](https://acmicpc.net/problem/2501), [2506](https://acmicpc.net/problem/2506), [2525](https://acmicpc.net/problem/2525) | [1233](https://acmicpc.net/problem/1233), [1252](https://acmicpc.net/problem/1252) | [1157](https://acmicpc.net/problem/1157) | 잠정 |

## 이전 전체 모집단 집계 및 도구 기록

| 레벨 | 전체 문제 수 | 초기 후보 |
|---|---:|---:|
| Bronze V | 미확정 | 25 |
| Bronze IV | 미확정 | 20 |
| Bronze III | 미확정 | 15 |
| Bronze II | 미확정 | 10 |
| Bronze I | 미확정 | 5 |
| 합계 | 미확정 | 75 |

- 확인일: 2026-11-28
- 기존 v3 API 및 전체 검색 응답 미확보. 현재 공식 API 안내: https://solved.ac/notices/261117-api
- 전체 데이터 확보 후 해당 시점의 BOJ 원본 ID·제목·레벨·출처·전체 건수 검증 및 고정.
- 후속 배정 도구 사용: `python tools/assign_curriculum.py verified_boj_bronze.csv --expected-count N` (백준 폴더에서 실행, N은 확인된 전체 건수). 입력: source,problem_id,title,level. source는 BOJ, level은 1~5. 선택 컬럼 prior_ac,python_status. 출력은 generated/에 분리하며 기존 기록 자동 덮어쓰기 없음.
- 도구 실행 후 기존 기록과 비교 검토하여 채택. 현재 전체 입력 미확보 및 실행 검증 미완료.

## DAY008 이후 운영 기록

- DAY008: Bronze V 12문제 배정 및 전부 정답 확인 (2026-12-17 종료 기록). [리뷰](DAY008/review.md)
- DAY009: Bronze V 미배정·미해결 우선. 일일 24문제(기존 12문제의 두 배)를 기본으로 실제 난이도 및 학습 시간에 따라 조정. 상위 단계 목표는 진입 시 재검토.
- DAY005~007 결과 복구 완료, 일부 코드 원문 미확보. 전체 목록 검증 전 전수 완료 선언 금지.
- DAY008에서 해결한 12개 고유 문제 번호는 CSV 반영, 재출제 제외.

- DAY009 잠정 배정(2026-12-17): 15740, 15962, 15963, 15964, 16170, 16394, 16430, 18096, 18108, 18301, 18409, 20254, 20492, 21300, 21598, 22193, 23234, 23235, 24078, 24082, 24262, 24309, 24568, 24736. 백준 Bronze V 공개 문제집을 참고하고 기존 CSV 및 확인 가능한 회차 번호와 대조. solved.ac 최신 개별 레벨 및 계정 전체 기해결 여부는 미검증. 기해결/제한 발견 시 교체.
