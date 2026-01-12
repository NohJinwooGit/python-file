""" person = {"name1": "홍길동","age":22, "s": [1,2,3]} # 이름:값 키:값
print(person)
print(type(person["s"]))
[22,2000,170]
# 나이, 학번, 키, 몸무게
student = {"name":"홍길동", "age":20, "grade":3}
print("이름 :", student["name"]) """

""" for i in range(1,10) :
    for j in range(2,10) :
        print('{} * {} = {}\t'.format(j,i,i*j), end='')
    print('') """

change = int(input("거스름돈을 입력하세요: "))

# 화폐 단위 설정
money = [50000, 10000, 5000, 1000, 500, 100, 10]

# 필요한 화폐 개수 계산
count = [0] * len(money)

for i in range(len(money)):
    count[i] = change // money[i]
    change = change % money[i]

# 결과 출력
for i in range(len(money)):
    print(money[i], "원", count[i], "개")

print(len(count))


