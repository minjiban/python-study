# 2026-12-23 조건문과 반복문

## 1. 오늘 배운 것
- 새로웠던 것: if 안에 또 if를 넣을 수 있고, if 아래에 print가 아닌 코드도 쓸 수 있다.
- 어려웠던 것: 반복문에서 어떤 줄을 안에 넣고 어떤 줄을 밖에 둘지 정하는 것
- 아직 헷갈리는 것: while 문제를 처음부터 혼자 설계하는 것

## 2. 개념 정리
- if / elif / else: 위에서부터 확인하고 처음 맞는 조건 하나만 실행한다.
- or: 둘 중 하나만 맞아도 True
- //, %: 몫과 나머지. `i % 2 == 0`이면 짝수
- for: 횟수가 정해진 반복. `range(1, 10)`은 1부터 9까지
- while: 멈출 때까지 반복. `break`로 빠져나온다.
- return / print: return은 결과를 돌려주고, print는 화면에 보여준다.
- **모듈**: import로 가져다 쓰는 파이썬 파일

## 3. 핵심 코드
```python
piggybank = 0

while True:
    number = int(input("숫자를 입력하시오: "))
    if number == 0:
        break
    piggybank = piggybank + number

print(f"합계: {piggybank}")
```

## 4. 오늘의 에러
| 문제 | 원인 | 해결 |
|---|---|---|
| 회원인데 할인이 안 됨 | 소문자 y를 다른 글자로 봄 | `or member == "y"` 추가 |
| TypeError | 입력값을 숫자로 안 바꿈 | `int()` 추가 |
| IndentationError | for 아래에 들여쓴 줄이 없음 | 4칸 들여쓰기 |
| 합계가 0으로 나옴 | 더하는 줄이 while 밖에 있음 | while 안으로 이동 |

## 5. 내일 할 일
- sum_until_zero.py 안 보고 다시 쓰기
- 비밀번호 맞히기, 요금 계산기 2탄