#업앤다운게임
import random
ranks = []

while True:
    menunum = int(input("해당하는 번호를 누르세요.\n 1)게임 시작 2)랭킹 보기 3) 도움말 4)관리자 모드 5)게임 종료"))
    
    if menunum == 1:
        answer = random.randint(1,25)
        numcount = 1
        while True:
            num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요."))
            if num == answer:
                print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                username = input("이름을 입력해 주세요 : ")
                ranks.append([numcount,username])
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
        
        #print(ranks)
        for i in range(1):
            ranks.sort()
            print(ranks[0])
            print(ranks[1])
            print(ranks[2])
            print(ranks[3])
            print(ranks[4])
    elif menunum == 3:
        print("게임 이용 중 문의사항이 있으신 경우 아래 연락처로 문의 바랍니다.")


    elif menunum == 5:  
        print("게임을 종료합니다.")
        break
    else:
        print("1~5번까지의 번호를 입력해주세요.")