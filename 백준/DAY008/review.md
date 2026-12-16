# DAY008 학습 리뷰

- 학습 종료 기록일: 2026-12-17
- 배정 난이도: Bronze V (현재 solved.ac 등급 독립 재검증 미실시)
- 배정 12문제 / 정답 12문제 / 미해결 0문제 / 달성률 100%
- 채점: 사용자 정답 보고 기준, 제출 결과 독립 재검증 미실시
- 최종 사용자 제출 코드 보존 (메타데이터 주석 추가)

## 문제별 결과

| 번호 | 문제명 | 결과 |
|---|---|---|
| [11021](https://acmicpc.net/problem/11021) | A+B - 7 | 정답 |
| [11022](https://acmicpc.net/problem/11022) | A+B - 8 | 정답 |
| [11382](https://acmicpc.net/problem/11382) | 꼬마 정민 | 정답 |
| [11654](https://acmicpc.net/problem/11654) | 아스키 코드 | 정답 |
| [11942](https://acmicpc.net/problem/11942) | 고려대는 사랑입니다 | 정답 |
| [13277](https://acmicpc.net/problem/13277) | 큰 수 곱셈 | 정답 |
| [14645](https://acmicpc.net/problem/14645) | 와이버스 부릉부릉 | 정답 |
| [14652](https://acmicpc.net/problem/14652) | 나는 행복합니다~ | 정답 |
| [14681](https://acmicpc.net/problem/14681) | 사분면 고르기 | 정답 |
| [14928](https://acmicpc.net/problem/14928) | 큰 수 (BIG) | 정답 |
| [15727](https://acmicpc.net/problem/15727) | 조별과제를 하려는데 조장이 사라졌다 | 정답 |
| [15733](https://acmicpc.net/problem/15733) | 나는 누구인가 | 정답 |

## 오답 및 개선

- 14652: `possilbe`와 `possible` 변수명 불일치로 NameError. 이중 반복문 O(N×M)을 몫과 나머지 연산 O(1)로 개선하여 정답. k=0 별도 분기는 불필요.
- 15733: 스마트 따옴표 사용 및 아포스트로피 뒤 공백 문제. 일반 따옴표와 이스케이프를 적용하여 정답.
- 15727: 양의 정수 올림 나눗셈을 조건문으로 처리. 일반화: (n + k - 1) // k.
- 14928, 13277: Python 큰 정수 처리. 인터프리터 버전별 십진 문자열 변환 자릿수 제한과 변환 비용에 유의.

## 핵심 복습

```python
# 1차원 번호 → 2차원 좌표 / 역변환
r, c = k // m, k % m
k = r * m + c

# 올림 나눗셈 (n >= 0, d > 0)
result = (n + d - 1) // d

# 문자열 내부 작은따옴표
print("I'm Sexy")
print('I\'m Sexy')

# 문자와 코드값 변환
ord('A')
chr(65)
```

## 다음 회차

- DAY009: Bronze V 유지, 미배정·미해결 문제 우선.
- DAY005~007 누락된 기록과 전수 모집단 확인 필요. 전체 진행률 산출 보류.
