# 몇 단인지 숫자를 입력받는다.
dan_number=int(input("몇 단: "))


# 1부터 9까지 반복하면서
for i in range (1,10):

#       단 X 숫자 = 결과를 한 줄씩 보여준다
    total = dan_number * i
    print(f"{dan_number} X {i} ={total}")