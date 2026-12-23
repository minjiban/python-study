# 저금통을 0으로 만든다 (한 번만)
piggybank = 0

# 계속 반복한다
    # 숫자를 입력받는다
while True: 
    number= int(input("숫자를 입력하시오: "))

    # 숫자가 0이면 멈춘다

    if number == 0:
        break
    # 저금통에 숫자를 더한다
    piggybank = piggybank + number

#합계를 보여준다 (한 번만)
print(f"합계: {piggybank}")