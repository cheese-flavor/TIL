'''
N: 격자, (r, c), 양분 5(기본), M: 나무 / 한 크기에 여러개도 가능
k년 지나고 살아있는 나무의 개수

1년마다 진행
봄: 자신의 나이만큼 양분 - , 나이 1 증가
    나무 여러개 -> 나이 어린애부터 / 자신의 나이만큼 못먹으면 죽음
여름: 봄에 죽은 나무 -> 양분으로 변함(죽은 나무 나이 // 2)
가을: 나무 번식 -> 나이 % 5 == 0 / 인접 8개영역 나이 1 나무 생성
겨울: 양분 추가, 입력으로 주어짐

입력:
N, M, K
배열내 각칸의 나무 개수
x, y, z = 해당 위치의 나무 나이 -> 실제 나무 개수(m)만큼
'''
# 초기설정
N, M, K = map(int, input().split())
# 겨울용 / k년마다 지급하는 배열 별 거름수
give = [list(map(int, input().split())) for _ in range(N)]
# 나이 리스트
age = [list(map(int, input().split())) for _ in range(M)]

# 트리 빈 배열 두고, 나이리스트에 맞춰서 리스트 추가
tree = [[[] for _ in range(N)] for _ in range(N)]
for t in age:
    r, c, a = t #(격자), (나이)
    tree[r-1][c-1].append(a)
    
grow = [[5]*N for _ in range(N)] # 양분용 배열

dr = [-1, -1, -1, 0, 1, 1, 1, 0] # 주변 나무 생성용
dc = [-1, 0, 1, 1, 1, 0, -1, -1]

for _ in range(K):
    
    # 격자내 나이 리스트를 돌며, 나이만큼 양분 배열 -, 나이 + 1
    # 나이 어린순으로 최신화(안해도 될듯, 늙은게 먼저 pop되니까 초기에만 정렬되면 됨) 
    # 나이만큼 안되면 pop() -> dead += [나이 // 2, ], 나이 리스트 끝나면 grow 해당 격자에 +dead
    
    # 봄여름 같이
    for r in range(N):  
        for c in range(N):
            new = [] # 새로 담을 배열
            dead = 0 # 죽어서 거름용
            
            if tree[r][c]:
                for a in tree[r][c]:
                    if grow[r][c] >= a:
                        new.append(a+1)
                        grow[r][c] -= a
                        
                    else:
                        dead += a//2
                        
            # 최신화          
            tree[r][c] = new 
            grow[r][c] += dead
            
            
    for r in range(N):  
        for c in range(N):
            
            # 가을: 나이 % 5 == 0 이 있을때, 맨앞에 1 추가
            if tree[r][c]:
                for t in tree[r][c]:
                    if t % 5 == 0:
                        
                        for d in range(8):
                            nr, nc = r+dr[d], c+dc[d]
                            if 0 <= nr < N and 0 <= nc < N:
                                tree[nr][nc].insert(0, 1)
                                
            # 겨울
            grow[r][c] += give[r][c]
   
    # 전체 나무의 개수가 0이 되버리면 미리 종료 / 아니면 개수만 정리하는 리스트 따로 둘까?
    total = sum(len(tree[r][c])
            for r in range(N)
            for c in range(N))
    
    if total == 0:
        break
            
# 반복문 종료 이후, 살아있는 나무 개수 제공
total = sum(len(tree[r][c])
            for r in range(N)
            for c in range(N))
print(total)
