max_iterations = 1000
eps = 0.01
matrix_A = [
    [-4, 2, 1],
    [-1, 5, 1],
    [2, 0, 3]
]
x01 = -5/-4
x02 = -5/5
x03 = 5/3
for i in range(max_iterations):
    x1 = (5 + 2 * x02 + x03)/4
    x2 = (5 - x1 + x03)/-5
    x3 = (2 * x1 - 5)/-3
    #print(f"{x1}, {x2}, {x3}, {x01}, {x02}, {x03}, {(abs(x1 - x01)/abs(x1))}, {(abs(x2 - x02)/abs(x2))}, {(abs(x3 - x03)/abs(x3))}")
    if((abs(x1 - x01)/abs(x1))<eps) and ((abs(x2 - x02)/abs(x2))<eps) and ((abs(x3 - x03)/abs(x3))<eps):
        print(f"Первый корень {x1:.6f}\nВторой корень {x2:.6f}\nТретий корень {x3:.6f}")
        break
    x01 = x1; x02 = x2; x03 = x3
else:
    print("Что то не то ")