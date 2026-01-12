# 야구게임
import random


""" while True:
    answer = random.randint(1,9999)
    while True:
        num = int(input("정답이라고 생각되는 네 자리 숫자를 입력해주세요."))
        if num == answer:
            print("정답입니다! 축하합니다!")
            break
        elif num >= answer:


            
    break """

# backlog
# 숫자 중복 방지
# 세 자리 숫자가 나올 경우


# 과제. 중복되지 않는 네자리 숫자 값 만들어내기

# 겹치지 않는 네 자리를 추출하기

answer = []

while len(answer) < 4:
    l = random.randint(1,9)
    if l not in answer:
        answer.append(l)
     
for a in answer:
    print(a, end="")