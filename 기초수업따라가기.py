""" rr =[10,20,30,40,50] """
#len으로 출력
""" for i in range(len(rr)):
    print(rr[i]," ", end = "") """
#범위로 출력
""" rr =[10,20,30,40,50]
for i in range(5):
    print(rr[i]," ", end="") """
""" z """

#리스트 슬라이싱을 통해 출력
""" for i in range(0,5):
    print(rr[0:5][i]," ", end="") """

#리스트 반복문 for in rr을 통해서 출력

""" for i in rr:
    print(i,"",end="") """

""" c = {"name1":"유재석","name2":"하하","name3":"노홍철"} """

""" for i in range(len(c)):
    print(values(c)) """

""" print(c.values()) """

""" for i in c:
    print(c[i],"/ ",end="")

print("\n우리는 무한도전~")
 """

""" print(c.get("name1")) """

""" for a in c:
    print(c[a])

print(c.values())
print(c.update({"name4":"박명수"})) """

""" c = {"name1":"유재석", "name2": "하하"}
print(c.update({"name3":"노홍철", "name4":"정준하","name5":"박명수"}))
print("우리는 무한~~도전", end = " ")
for i in c:                     # 딕셔너리 데이터 추출 시 key !!! i는 key 값으로 받음~~~
    print(c[i],end = " ") """

""" 
c = {"name1":"유재석", "name2": "하하"}
print(c.update({"name3":"노홍철", "name4":"정준하","name5":"박명수"}))
print("우리는 무한~~도전", end = " ")
i = 0
while True:
    if i < 5:
        x = (f"name{i+1}")
        print(c[x], end = "")
        i += 1 """

scores = [95, 72, 60, 88, 45, 67]
high = []
middle = []
low = []

for i in scores:
    if i >= 80:
        high.append(i)
    elif i >= 60:
        middle.append(i)
    else:
        low.append(i)

print(high)
print(middle)
print(low)


