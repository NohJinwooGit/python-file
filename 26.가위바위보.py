
""" c = ["가위","바위","보"]
a = random.choice(c)
print(a) """
# 사용자가 입력을 하면 입력한 값과 랜덤으로 나온 값과 비교해서
# 승/패를 만듭니다
# 1. 게임 시작
#   1. 3판 2선승제
#   2. 단일 게임
#   3. 묵찌빠(심화)
#2. 게임 종료

import random

pattern = ["가위","바위","보"]

while True:
    menunum = int(input("해당하는 번호를 누르세요.\n 1.게임 시작 2.게임 종료"))
    if menunum == 1:
        gametype = int(input("원하시는 게임을 선택해주세요. \n 1. 단일 게임 \n 2. 3판 2선승제 게임"))
        if gametype == 1:
            com1 = random.choice(pattern)
            user1 = input("가위,바위,보 중 원하는 것을 선택해 주세요.")
            if user1 == "가위":
                if com1 == "가위":
                    print("비겼습니다.")
                elif com1 == "바위":
                    print("컴퓨터가 이겼습니다.")
                elif com1 == "보":
                    print("축하합니다! 당신이 이겼습니다.")
            if user1 == "바위":
                if com1 == "가위":
                    print("축하합니다! 당신이 이겼습니다.")
                elif com1 == "바위":
                    print("비겼습니다.")
                elif com1 == "보":
                    print("컴퓨터가 이겼습니다.")
            if user1 == "보":
                if com1 == "가위":
                    print("컴퓨터가 이겼습니다..")
                elif com1 == "바위":
                    print("축하합니다! 당신이 이겼습니다.")
                elif com1 == "보":
                    print("비겼습니다.")

        userwin = 0
        comwin = 0
        
        if gametype == 2:
            while True:            
                com2 = random.choice(pattern)
                user2 = input("가위,바위,보 중 원하는 것을 선택해주세요")
               
                if user2 == "가위":
                    if com2 == "가위":
                        print("비겼습니다.")
                    elif com2 == "바위":
                        print("컴퓨터가 이겼습니다.")
                        comwin += 1
                    elif com2 == "보":
                        print("축하합니다! 당신이 이겼습니다.")
                        userwin += 1
                if user2 == "바위":
                    if com2 == "가위":
                        print("축하합니다! 당신이 이겼습니다.")
                        userwin += 1
                    elif com2 == "바위":
                        print("비겼습니다.")
                    elif com2 == "보":
                        print("컴퓨터가 이겼습니다.")
                        comwin += 1
                if user2 == "보":
                    if com2 == "가위":
                        print("컴퓨터가 이겼습니다.")
                        comwin += 1
                    elif com2 == "바위":
                        print("축하합니다! 당신이 이겼습니다.")
                        userwin += 1
                    elif com2 == "보":
                        print("비겼습니다.")
        
                if userwin == 2:
                    print("당신의 승리입니다.")
                    break
                elif comwin == 2:
                    print("컴퓨터의 승리입니다.")
                    break

               
    if menunum == 2:
        print("게임을 종료합니다.")
        break
    else:
        print("1~2번까지의 번호를 입력해주세요.")