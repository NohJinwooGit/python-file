#사용자 정의 함수 def
def show_students():
    print("학생 목록 출력")
    print("kim - 90점")
    print("lee - 80점")

show_students()
show_students()
#조건
#1. 2번 이상 반복이 된다.
#2. while / if 구조 자체가 반복이 된다.
#3. 한 함수가 입력/처리/출력 -> 나누기
#4. 한 번 고치면 여러 곳을 고쳐야 한다.

#def 함수이름(매개변수):
# ex: def 함수이름(a,b):
""" def 함수이름(매개변수):
    실행할 코드

함수이름(매개변수) """ 

def add(a,b):   #a b는 매개변수
    return a + b  #연산을 하고, 가지고 있는다. -> 반환(돌려준다)
print(add(3,4)) #인자 인수
print(add(23,34))

def add2(a,b="안녕하세요"):  
    print(b, a)

#가변인자
def total(*args):
    print(args)
total(1,2,3,4) #튜플 - 변하지 않는 

def sum_all(*nums):
    total = 0
    for n in nums:
        total += n
    return total
print(sum_all(1,2,3,4,5))

#가변 딕셔너리
def show_info(**kwargs):
    print(kwargs)

def show_info(**info):
    for k, v in info.items():
        print(k, ":", v)
show_info(name="kim", score=[80,90], grade="c")        

def example(a,*args, **kwargs):
    print(a)
    print(args)
    print(kwargs)
example(1,2,3,4,name="노진우")

#업앤다운 -> 로또번호 -> 가위바위보
#업앤다운 - 게임만 def game()
game()
if a = "1"
    게임 -> game()

#제 코드 괜찮나요...?
#어떤 걸 먼저.. 해야하나요?
#뼈대 -> 핵심 기능 -> 테스트 -> 리팩토링
#뼈대 1번 게임 시작 / 2번 게임 종료
#옵션 -> input"1" / 1 - 문자->/숫자->
#핵심기능 : 게임을 만든다.
#핵심기능 -> 뼈대
#테스트 -> 문제찾기
#리팩토링(결과는 같은데.. 구조나 함수 묶기)
#메뉴
#입력 -> 게임 -> 출력 3
#출력 -> 정답입니다. 3이였고, 시도횟수 n회였습니다.
#테스트 -> 문자/숫자 예외 다른 방식이 있을까? else?
#리팩토링
#main.py / print.py / test.py 원래는 구분 분할하여 만든다.def game1()

# def를 왜 사용해야 하는가
def #하드웨어 - 아이폰 max
def game1()
    #소프트웨어 - 로또번혼 추출게임 // 게임을 업데이트 할 때, 해당 함수만 갈아끼면 게임변경이 가능하다는 등으로 활용이 가능하다.
def game2()
def game3()
def game4(a,b)
    실행할 코드
    v = a + 1
    n = b + 1
    retrun v, n
    if a ==
        return a
    elif b ==
        return b
        
