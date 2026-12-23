# 문제 1 : for로 1부터 10까지 더해서 55 만들기

total = 0
for i in range(1,11):
    total= total + i

print(f"합계: {total}") #들여쓰지 않은 줄: 반복이 끝난 뒤 한번만 실행


# 문제 2: 1부터 100까지 짝수만 더하기 → 2550

total = 0
for i in range (1,51):
    total = total + (i * 2)

print(f"합계: {total}")

# if 조건문 써서, 짝수인 것만 골라 더하기 

total = 0
for i in range (1,101):
    if i % 2 == 0:
        total= total + i
print(f"합계: {total}")