age = int(input("나이: "))


if age < 0:
    print("잘못된 나이입니다")
else:
    member = input("회원이면 Y 아니면 N로 답하시오: ") 
    if age < 8:
        price = 0
    elif age <= 18:
        price = 10000
    elif age <= 64:
        price = 15000
    else:
        price = 5000

    if member == "Y" or member == "y":
        price = 0.8 * price
        print("회원은 20% 할인")



    print(f"{int(price)}원")