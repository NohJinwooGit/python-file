#구구단
#for문 연산을 위해서 작성하고...
#input을 통해서 몇 단 입력할까요?
#출력 2 X 1 = 2 ~ 2 X 9 = 18 까지


n = int(input("몇 단 입력할까요? "))
for i in range(1,10):
    print(n," X ",i, " = ", n*i)


n"""  = int(input("몇 단을 입력할까요? : "))
for i in range (1,10):
    print(f"{n} X {i}= {n*i}")

    print("2 X 1 = 2")   #강사님 정답 """