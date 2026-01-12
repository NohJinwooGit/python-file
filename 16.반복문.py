#반복문
""" for 변수 in 반복횟수/범위 :
    print(변수)
     """
# 숫자를 반환 받는 for문
""" for i in range(5):# 0 1 2 3 4
    print(i)
# 문자 자체를 반복하는 for문
for i in range(5):
    print("안녕하세요")

for i in range(5):
    print(f"{i+1}위 입니다.")


for i in range(1,6): # 1 2 3 4 5 (start, end)
    print(f"{i}위 입니다.")
 """
#300400500

""" for i in range(3,6):
    print(i*100, end="") """

""" for i in range(1,6,2): #(start, end, step)
    print(i) """ # 1+step
#3의 배수를 100까지만 출력하는 코드를 작성해 보기.
# step 3의 배수
# step 사용하지 않고, if를 사용한 3의 배수를 출력

""" for i in range(3,100,3):
    print(i)
 """
""" i = 3

if i == 3:
    print(i*3) """

""" for i in range(3,100):
    if i%3 ==0 :
        print(i)
 """

#for문은 무조건 1개만 / input("몇 층 찍으실건가요?")

"""
*
**
***
****




 ****
  ***
   **
    *
    
    
    
    *
   ***
  *****
 *******
   """
    


""" for i in range(5):
    i="*"
    print(i) """

""" if i == "*":
    i="*"
    for i in range(5):
        print(i) """

""" x = int(input("몇 층을 찍으실건가요?"))
for i in range(1,x+1):
    print("*"*i)   #1번 정답 """

""" for i in range(5):
    print("안녕"*2) """

""" x = int(input("몇 층을 찍으실건가요?"))
for i in range(1,x+1):
    print(" "*(i-1),end="")
    print("*"*(x-i+1))     #2번 정답 """

""" x = int(input("몇 층을 찍으실건가요?"))
for i in range(1,x+1):
    print(" "*((2*x-1+1-2*i)//2),end="")
    print("*"*(2*i-1), end="")
    print(" "*((2*x-1-1-2*i)//2)) #3번 정답 """



n = int(input("몇 층 찍을까요? : "))
for i in range(1, n + 1):
    print("*" * i)
    
n = int(input("몇 층 찍을까요? : "))
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * i)

n = int(input("몇 층 찍을까요? : "))
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))

강사님 정답