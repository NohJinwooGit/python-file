#내장/외장 라이브러리 
import random #내장 라이브러리
# a = random.randint(1,100) #1부터 100까지 정수값 반환

#업앤다운
# ex: 정답: 56 input = 40 , 56>40 "더 높게 입력해주세요!"
# 값을 맞추면 "정답입니다! {}이였고, 시도횟수는 {}번이였습니다."
# 게임이 끝나면 > 메뉴
# 2번을 누르면 종료되는 게임

""" 
#예시 
print(a)
while True:
    if x ==1:
        print("게임 시작합니다.")
         """
""" while True:
     x = input("1. 게임시작, 2. 게임종료")
     if x == "1":
          print(print("게임을 시작합니다."))
     elif x == "2":
          print("게임을 종료합니다.")
          break
      """

""" 
#게임 본편
answer = random.randint(1,100)

while True:
    num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요."))
    if num == answer:
        print("정답입니다.")
        break
    elif num > answer:
        print("더 작은 숫자를 입력해 주세요.")
    elif num < answer:
        print("더 큰 숫자를 입력해 주세요.")
    else:
        print("올바른 숫자를 입력해 주세요.")
     """



#메뉴로 돌아가기
""" while True:
    menunum = int(input("게임을 즐기시려면 1번, 나가시려면 2번을 누르세요."))
    if menunum == 1:
        answer = random.randint(1,100)
        while True:
            num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요."))
            if num == answer:
                print("정답입니다.")
                break          
            elif num > answer:
                print("더 작은 숫자를 입력해 주세요.")
            elif num < answer:
                print("더 큰 숫자를 입력해 주세요.")
            else:
                print("올바른 숫자를 입력해 주세요.")
    elif menunum == 2:
        print("게임을 종료합니다.")
        break
    else:
        print("1번 혹은 2번을 입력해주세요.") """

""" # 횟수 추가하기(최종)
while True:
    menunum = int(input("게임을 즐기시려면 1번, 나가시려면 2번을 누르세요."))
    if menunum == 1:
        answer = random.randint(1,100)
        numcount = 1
        while True:
            num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요."))
            if num == answer:
                print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                break          
            elif num > answer:
                print("더 작은 숫자를 입력해 주세요.")
                numcount += 1
            elif num < answer:
                print("더 큰 숫자를 입력해 주세요.")
                numcount += 1
            else:
                print("올바른 숫자를 입력해 주세요.")
                numcount += 1
    elif menunum == 2:
        print("게임을 종료합니다.")
        break
    else:
        print("1번 혹은 2번을 입력해주세요.")

 """

while True:
    menunum = int(input("게임을 즐기시려면 1번, 나가시려면 2번을 누르세요."))
    if menunum == 1:
        answer = random.randint(1,100)
        numcount = 1
        while True:
            num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요."))
            if num == answer:
                print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                break          
            elif num > answer:
                print("더 작은 숫자를 입력해 주세요.")
                numcount += 1
            elif num < answer:
                print("더 큰 숫자를 입력해 주세요.")
                numcount += 1
            else:
                print("올바른 숫자를 입력해 주세요.")
                numcount += 1
    elif menunum == 2:
        print("게임을 종료합니다.")
        break
    else:
        print("1번 혹은 2번을 입력해주세요.")