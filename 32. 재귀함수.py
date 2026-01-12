#재귀 함수
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)
    
print(factorial(5))  # 120

""" 5 * factorial(5-1)
4 * factorial(5-1)
3 * factorial(5-1)
2 * factorial(5-1)
factorial(1)
 """

def fibonacci(n):
    if n <= 2:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)
    

fibonacci(5)
= fibonacci(4) + fibonacci(3)
fibonacci(4)
= fibonacci(3) + fibonacci(2)
fibonacci(3)
= fibonacci(2) + fibonacci(1)