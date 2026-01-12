money = [50000, 10000, 5000, 1000, 500, 100, 10]

count = [0] * len(money)
for i in range(len(money)):
    count[i] = change // money[i]
    change = change % money[i]