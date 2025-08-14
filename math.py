import math
print("Решение квадратного уровня")

a = float(input("Введите a: "))
b = float(input("Введите b: "))
c = float(input("Введите с: "))

if a == 0:
    print("a не может быть равен 0 так как это квадратное уравнение")
else:
    D=math.pow(b, 2)-4* a * c
    print("Дискриминант равен: ", D)

if D > 0:
    x1 = (-b+math.sqrt(D))/(2*a)
    x2 = (-b-math.sqrt(D))/(2*a)
    print("x1: ", x1)
    print("x2: ", x2)
elif D == 0:
    x = (-b)/(2*a)
    print("Уравнение имеет один корень x: ", x)
else:
  print("error")