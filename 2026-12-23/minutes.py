# 분을 입력받는다
time = int(input("분을 입력하세요: "))

# 시간, 분 계산
hour = time // 60
minute =  time % 60

#몇 시간 몇 분인지 보여준다.
print(f"{hour}시간 {minute}분")