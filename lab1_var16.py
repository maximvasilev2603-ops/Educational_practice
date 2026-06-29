import math

x = 0 
eps  = 0.01
a = 0; b = 0
max_iterations = 1000
def f(x):
    return 2 * x ** 3 + x ** 2 - 4

i = 0
while(f(i) < 0):
    i += 1
else:
    a = i-1; b = i
    print(f"a = {a}, b = {b}")

def df(x):
    return 6 * x ** 2 + 2 * x

def g(x):
    return ((4 - x ** 2) / 2) ** (1/3)     
  
def simple_iteration():
    x0 = a
    for i in range(max_iterations):
        x1 = g(x0)
        if abs(x1 - x0) < eps:
            break
        x0 = x1
    else: 
        print(f"Метод простой итерации не сошёлся за {max_iterations} итераций")
    print("Метод простой итерации")
    print(f"Приближённый корень: {x0:.6f}\n")
    
def Newtons_method():
    x0 = b
    for i in range(max_iterations):
        x1 = x0 - f(x0)/df(x0)
        if abs(x1 - x0) < eps:
            break
        x0 = x1
    else: 
        print(f"Метод Ньютона не сошёлся за {max_iterations} итераций")
    print("Метод Ньютона")
    print(f"Приближенный корень {x1:.6f}\n")
simple_iteration()
Newtons_method()