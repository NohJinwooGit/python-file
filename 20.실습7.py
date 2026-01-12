#중첩 for문

""" for dan in range(2,5):
    print(dan, "단")
    for num in range(1,10):
        print(f"{dan} X {num} = {dan * num}") """



""" n = int(input("몇 층 찍을까요? : "))
for i in range(1, n + 1):
    print("*" * i) #참고자료 """


""" for i in range(1,6):
    for p in range(1):
        print("*"*i) """

""" 
print("1층 입니다.")
for i in range(1,2):
    print("*"*i)
print("2층 입니다.")
for i in range(1,3):
    print("*"*i)
print("3층 입니다.")
for i in range(1,4):
    print("*"*i)
print("4층 입니다.")
for i in range(1,5):
    print("*"*i)
print("5층 입니다.")
for i in range(1,6):
    print("*"*i)
 """


""" for i in range(1,4):
    print(f"{i}층 입니다.")
    for i in range(1,i+1):
        print("*"*i) """


""" n = int(input("몇 층 찍을까요? : "))
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * i) """

""" for i in range(1,5):
    for j in range(i-1):
        print(" " * (j-1) + "*" * j) """

""" for i in range(1,5) """


""" q = int(input("몇 층을 입력하시겠어요 ? : "))
for i in range(q+1):
    print("*"*(i) , end="")
    for j in range(i+1):
        print(" ", end="")
    print()
print()              #1번


q = int(input("몇 층을 입력하시겠어요 ? : "))
for i in range(q,0,-1):
    print(" "*(q+1-i), end="")
    for j in range(i):
        print("*", end="")
    print()
print()             #2번


q = int(input("몇 층을 입력하시겠어요 ? : "))
for i in range(q):
    print(" "*(q+1-i), end="")
    for j in range(2*i+1):
        print("*", end="")
    print() """     #3번

""" for i in range(5):
    print("*", end = "") """

N=int(input("몇 단? :"))
N+=1
for i in range(1,N):
    for j in range(1,N-i):
        print(" ", end="")
        