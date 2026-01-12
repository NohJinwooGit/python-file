#전역변수 / 지역변수
import random
""" def game()#먼저 선언해주기
    n = 0 #지역 변수
    return n


c = 0 #전역변수
n = 0 #전역변수
while
for
if
game(c, n)
    game(a, b)) ?? c?
    n = 3 add(3,4)
    random.random
elif
    game()

#전역/지역 """

""" x = 10 #전역
def func():
    y = 5 #지역
    print(x)
    print(y)
    return y
func() """
#실행 가능
""" x = 10
def func1(): #연산만 할 수 있도록
    x = x + 1
    return x + 1
func1() """
#immutable(변경 할 수 없는) vs mutable(변경 할 수 있는)
#immutable
#숫자, 문자, 튜플
#mutable
#리스트, 딕셔너리, 셋
data1 = {"x":10}
def func3(s):
    s["x"] += 1
func3(data1)
print(data1) #원본 수정 출력

#원본 유지 o
data2 = {"x":10}
def func4(s):
    data3 = s.copy()
    data3["x"] += 1
    return data3
new_data = func4(data2)
print(data2)    #원본
print(new_data) #수정본

# 1. 업앤다운 게임 def 묶어서 전체 코드 업로드 (선행)
# 2. 업앤다운 게임 def main(), ask(), input() 하나씩 묶기 입력/출력/게임/메뉴

#업앤다운 메뉴 / 업앤다운 게임 / 업앤다운 출력, 입력
#로또번호 메뉴 / 로또번호 실행 / 로또번호 출력, 입력