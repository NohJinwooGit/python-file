#while문을 사용해서
# 1을 누르면 "게임 시작"
# 2를 누르면 "게임 종료" -> while 종료됨


""" n = int(input("숫자키를 입력해 주세요."))

while True:
    if n == 1:
         print("게임 시작")
         n=int(input("게임을 다시 시작하려면 1, 종료하시려면 2를 눌러주세요."))
    if n == 2:
         
         print("게임 종료")
         break """
    

while True:
     x = input("1. 게임시작, 2. 게임종료")
     if x == "1":
          print(print("게임을 시작합니다."))
     elif x == "2":
          print("게임을 종료합니다.")
          break       #강사님 정답