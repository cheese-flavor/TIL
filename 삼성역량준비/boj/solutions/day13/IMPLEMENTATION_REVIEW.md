# Day 13 — 누적 구현 복습

- 2026-12-07~08, 13/16 완료(81.25%). 완료는 힌트 및 수정 후 구현 포함; 독립 숙련 인증이나 플랫폼 정답 아님.
- 실제 대화에서 확인한 오류 중심. 아래 코드는 복습용 핵심 패턴이며 기출 제출 코드가 아님.
- 별도 코드 실행 검증 미수행. 다음 Day 기본 BFS·DFS 무힌트 작성 및 반복 오류 변형 재시험.

| 번호 | 과제 | 오류 및 핵심 수정 | 다음 상태 |
| --- | --- | --- | --- |
| 01 | 기본 BFS | 방문 개수와 거리 혼동, 큐 상태 일관성, 도달 불가 반환 | 재시험 |
| 02 | 거리 배열 BFS | -1 미방문, 시작 0, 거리 +1, 명시적 반환 | 재시험 |
| 03 | 연결 요소 DFS | visited 복원 금지, 함수 진입 시 방문 | 최우선 |
| 04 | 전체 그룹 분리 | 전체 visited 유지, 그룹별 리스트 초기화 | 최우선 |
| 05 | 조합 DFS | i+1, 종료 return, 리스트 복사, pop | 최우선 |
| 06 | 순열 DFS | 전체 인덱스, visited 복원, 결과 복사 | 재시험 |
| 07 | 전체 회전 | 90도 (r,c)→(c,N-1-r), 반복 호출 | 재시험 |
| 08 | 부분 회전 | 행별 복사, 상대 좌표 및 시작점 보정 | 최우선 |
| 09 | 최소 정사각형 | size→sr→sc, range(N-size+1), 첫 만족 return | 재시험 |
| 10 | 객체 좌표 회전 | 배열 불필요, 절대/상대 구분, 원본 좌표 보존 | 최우선 |
| 11 | 다중 우선순위 | 비교용 튜플과 원본 분리, min, 최대 기준 음수 | 재시험 |
| 12 | DFS 성공/실패 | 현재 blocked 먼저, 하위 False 전파 | 최우선 |
| 13 | 재귀 연쇄 이동 | 경계 먼저, 다음 객체 이동 후 현재 이동 | 재시험 |
| 14 | 역방향 BFS·경로 복원 | 미실시 | 이월 |
| 15 | 동시 갱신·객체 ID | 미실시 | 이월 |
| 16 | 방향·순환 좌표 | 미실시 | 이월 |

## 핵심 복습 코드

### 연결 요소 DFS
```python
def dfs(r, c):
    group.append((r, c))
    visited[r][c] = True
    for d in range(4):
        nr, nc = r + dr[d], c + dc[d]
        if 0 <= nr < N and 0 <= nc < N:
            if not visited[nr][nc] and board[r][c] == board[nr][nc]:
                dfs(nr, nc)
```

### 조합과 순열
```python
def combination(start, comb):
    if len(comb) == 2:
        selected.append(comb[:])
        return
    for i in range(start, len(arr)):
        comb.append(arr[i])
        combination(i+1, comb)
        comb.pop()

def permutation(perm):
    if len(perm) == 2:
        selected.append(perm[:])
        return
    for i in range(len(arr)):
        if not visited[i]:
            visited[i] = True
            perm.append(arr[i])
            permutation(perm)
            perm.pop()
            visited[i] = False
```

### 부분 회전 및 객체 좌표
```python
def rotate_part(board, sr, sc, size):
    new_board = [row[:] for row in board]
    for r in range(size):
        for c in range(size):
            new_board[sr+c][sc+size-r-1] = board[sr+r][sc+c]
    return new_board

def rotate_position(r, c, sr, sc, size):
    if sr <= r < sr+size and sc <= c < sc+size:
        nr = sr + c - sc
        nc = sc + size - 1 - (r-sr)
        r, c = nr, nc
    return r, c
```

### 우선순위
```python
def select_attacker(turrets):
    candidates = []
    for r, c, power, time in turrets:
        priority = (power, -time, -(r+c), -c)
        candidates.append((priority, (r, c, power, time)))
    return min(candidates)[1]
```

### 실패 전파와 연쇄 이동
```python
def dfs(num):
    if num in blocked:
        return False
    for new in graph[num]:
        if not dfs(new):
            return False
    return True

def push(idx):
    nidx = idx + 1
    if nidx >= len(board):
        board[idx] = 0
        return
    if board[nidx] != 0:
        push(nidx)
    board[nidx] = board[idx]
    board[idx] = 0
```

- 다음 마감: 기본 BFS·DFS 작성, 반복 실패 최우선 2~4개 무힌트 재구현, 이월 3개 순환. lambda 학습 강제하지 않음.
- [공통 훈련 목록](../../IMPLEMENTATION_REVIEW.md)
