#조건문
""" id = input()

if id == "jinwoo":
    password = input()
    if password == "1111":
        print("로그인 완료되었습니다.")
    else:
        print("비밀번호를 확인해주세요.")
else:
      print("아이디를 확인해주세요.") """


#다중, 중첩 조건문
#로그인을 하고,
#사용한 금액이 어느정도인가요? input

""" 1천만원
5천만원
1억
등급 어떤 등급이고, 혜택은 어떤 게 있다. """

""" id = input()

if id == "jinwoo":
    password = input()
    if password == "1111":
        print("로그인 완료되었습니다.")
        expense = input()
        if expense >= "500000":
            print("블랙 등급 회원입니다. CU 5,000원 할인권을 드립니다.")
        elif expense >= "300000":
            print("그린 등급 회원입니다. 새콤달콤을 드립니다.")
        else:
            print("아무 등급도 아닙니다.. 더 소비하세요.")

    else:
        print("비밀번호를 확인해주세요.")
else:
    print("아이디를 확인해주세요.") """

""" 
id = "admin"
p = "1234"
if id == "admin" and p = "1234":
    print("로그인이 완료되었습니다.")
    p = input("고객님의 사용금액은 어느정도인가요?")
    if p >= 100000000:
    elif p >= 50000000:
    else:
        print("혜택이")
else:
    print("아이디 혹은 비밀번호가 틀렸습니다.") """

#여러분의 지갑에 얼마 있나요? 카드에...
t = "오늘 점심은..."
""" 20000원
오늘 점심은... 치킨이다!
10000원
오늘 점심은... 떡볶이다!
1000원
오늘 점심은... 굶는다!
 """

print("현재 소지하고 계신 금액을 입력해 주세요.")
gold= int(input())
if gold >= 20000:
    print(f"{t} 치킨이다.")
elif gold >= 10000:
    print(f"{t} 떡볶이다.")
else:
    print(f"{t} 굶는다.")    
