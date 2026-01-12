""" #자료구조 - 리스트/튜플/딕셔너리/셋
nums = [1,2,3] #리스트 : 순서가 있고, 값을 바꿀 수 있다.
num = (1,2,3) #튜플 : 순서가 있지만, 값을 바꿀 수는 없다.
person = {"name1":"김병철", "name2":"홍길동"} #딕셔너리 : 이름:값(키:값)
u = {1,2,3} #셋 : 중복을 허용하지 않는 구조입니다.

#리스트
numss = [1,2,3]
print(numss[1]) #2
print(numss[2]) #인덱스 번호
#값 변경
numss[2] = 25
print(numss)
nums2 =[34,27,121]
print(numss+nums2)

#구조변경 - 리스트 반복문
for n in nums2:
    print(n*3)

for n in range(len(nums2)): #3 0 1 2
    print(n*3) """

#리스트 슬라이싱
nums = [10,20,30,40,50]
print(nums[1:4]) #range
print(nums[:4])
print(nums[2:])
print(nums[::2])
print(nums[::-1])

scores = [70, 75, 65, 43, 14] #-3 -2 -1 0 1 2 3 4
r_scores = scores[-3:]
print(r_scores) #최근 점수를 받겠다.

#리스트 메서드 - 도구, 방법
#리스트.메서드()
nums = []
# nums = 0
nums.append("노진우") #이름 추가
nums.append(12) #12 숫자 추가
nums.append([10,20]) #10,20추가
print(nums) #선입선출로 되어, 왼쪽부터 노출된다.
#2차원 리스트 ['노진우', 12, [10, 20]]  -> 노진우는 0번 12는 1번 [10,20]은 2번
print(nums[2][1]) #인덱스 번호로 호출
nums.insert(0,20)
print(nums)
nums.extend([10,20])
print(nums)
nums.extend("코끼리")
print(nums)
nums.extend(["코끼리"])
print(nums)

#특정 조건 만족시 명단 추가
for s in scores:
    if s >=75:
        nums.append(s)
print(nums)

#삭제
nums.remove(20) #지정 값 삭제
print(nums)
#삭제2 - pop() 인덱스로 삭제 및 반환 - 메모리에는 보관이 되어 있다.
last = nums.pop(2) #[10,20] 저장 후 삭제
print(last)
print(nums)
#삭제3 - 별도 보관 없이 삭제
del nums[0]
print(nums)
#삭제4
""" nums.clear() #초기화
print(nums) """
#리스트 길이 확인 - len
print(len(nums)) #정수 - range(len*)
#개수(탐색) - count
print(nums.count(12))
#위치 찾기(탐색) - index
print(nums.index(12))


#순서 정렬 sort()
nums = [30, 10, 20]
""" nums.sort(reverse=True) #False 오름차순/True 내림차순
nums.sort() """
print(nums)
#뒤집기 - reverse()
nums.reverse()
print(nums)
