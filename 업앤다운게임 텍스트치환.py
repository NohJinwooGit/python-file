""" s = [[3,"홍길동"],[4,"노진우"],[2,"장길산"]]
s.sort()
print(s)
print(s[0])
print(f"안녕하세요. {s[0][1]}님, 당신은 {s[0][0]}등입니다.")

for i in range(1):
    s.sort()
    print(s[0])
    print(s[1])
    print(s[2])
 """
""" text = "  Hello Python World  "
print("원본 문자열:", repr(text))
 """
#업앤다운게임
import random
ranks1 = []
ranks2 = []
ranks3 = []

lownumtext = "더 작은 숫자를 입력해 주세요."
highnumtext = "더 큰 숫자를 입력해 주세요."
correcttext = "올바른 숫자를 입력해 주세요."

lownum = repr(lownumtext)
highnum = repr(highnumtext)
correctnum = repr(correcttext)

while True:
    menunum = int(input("해당하는 번호를 누르세요.\n 1)게임 시작 2)랭킹 보기 3) 도움말 4)관리자 모드 5)게임 종료"))
    
    if menunum == 1:
        level = int(input("원하시는 레벨 난이도를 입력해주세요. 1번 low, 2번 middle, 3번 high"))
        if level == 1:
            answer = random.randint(1,50)
            numcount = 1
            while True:
                num = int(input("1부터 50사이 정답이라고 생각되는 숫자를 입력해 주세요."))
                if num == answer:
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                    username = input("이름을 입력해 주세요 : ")
                    ranks1.append([numcount,username])
                    break          
                elif num > answer:
                    print(lownum)
                    numcount += 1
                elif num < answer:
                    print(highnum)
                    numcount += 1
                else:
                    print(correctnum)
                    numcount += 1
        if level == 2:
            answer = random.randint(1,100)
            numcount = 1
            while True:
                num = int(input("1부터 100사이 정답이라고 생각되는 숫자를 입력해 주세요."))
                if num == answer:
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                    username = input("이름을 입력해 주세요 : ")
                    ranks2.append([numcount,username])
                    break          
                elif num > answer:
                    print(lownum)
                    numcount += 1
                elif num < answer:
                    print(highnum)
                    numcount += 1
                else:
                    print(correctnum)
                    numcount += 1
        if level == 3:
            answer = random.randint(1,500)
            numcount = 1
            while True:
                num = int(input("1부터 500사이 정답이라고 생각되는 숫자를 입력해 주세요."))
                if num == answer:
                    print(f"정답입니다. 정답은{answer}이었고, 시도횟수는 {numcount}였습니다.")
                    username = input("이름을 입력해 주세요 : ")
                    ranks3.append([numcount,username])
                    break          
                elif num > answer:
                    print(lownum)
                    numcount += 1
                elif num < answer:
                    print(highnum)
                    numcount += 1
                else:
                    print(correctnum)
                    numcount += 1

    elif menunum == 2:
        ranks1.sort()
        print("초급 난이도 랭킹입니다.")
        if len(ranks1) >=5:
            for i in range(5):
                print(ranks1[i])
        if len(ranks1) < 5:
            for i in range(len(ranks1)): 
                print(ranks1[i])
        ranks2.sort()
        print("중급 난이도 랭킹입니다.")
        if len(ranks2) >=5:
            for i in range(5):
                print(ranks2[i])
        if len(ranks2) < 5:
            for i in range(len(ranks2)): 
                print(ranks2[i])
        ranks3.sort()
        print("상급 난이도 랭킹입니다.")
        if len(ranks3) >=5:
            for i in range(5):
                print(ranks3[i])
        if len(ranks3) < 5:
            for i in range(len(ranks3)):
                print(ranks3[i])
    
    elif menunum == 3:
        print("게임 이용 중 문의사항이 있으신 경우 아래 연락처로 문의 바랍니다.")


    elif menunum == 5:  
        print("게임을 종료합니다.")
        break
    else:
        print("1~5번까지의 번호를 입력해주세요.")