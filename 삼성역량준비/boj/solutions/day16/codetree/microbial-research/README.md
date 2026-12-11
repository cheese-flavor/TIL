# 미생물 연구

- 2025년 상반기 오후 1번, Level 13 (기존 카탈로그 기준)
- [문제 원문](https://www.codetree.ai/ko/frequent-problems/samsung-sw/problems/microbial-research/description)
- CodeTree 정답: 사용자 보고. 플랫폼 제출 원문 대조 및 독립 채점 미수행.
- [사용자 공유 최종 코드](solution.py): 대화의 정답 보고 코드 보존(원본 주석 포함).
- 숙련도: 단계별 힌트 후 정답, 독립 재작성 미확인.

## 풀이 접근

직사각형 덮어쓰기 → ID별 DFS 연결 요소 수집 및 분리 삭제 → 상대 좌표 변환 → 배치 검사 후 일괄 기록 → 인접 ID 쌍 집계

## 복잡도

O(QN⁴) 시간, O(N²) 공간

## 구현 오류 및 개선점

끝 경계 제외, size 관리 제거, 동일 ID 재발견 시 dead 추가, found/possible 초기화, 실제 위치는 arr에서 관리

## 복습용 반례

두 그룹으로 분리, 우회 연결 유지, 배치 실패, 인접 쌍 중복. 별도 실행 미수행.
