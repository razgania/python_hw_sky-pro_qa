import math
def square(a):
    return math.ceil(a * a)
sum = float(input("Длина стороны - "))
result = square(sum)
print(result)