import math

def integral(func_str, a, b, n=1000):
    
    
    def f(x):
        # dicionário com funções matemáticas permitidas
        return eval(func_str, {"x": x, "sin": math.sin,"seno": math.sin, "cos": math.cos,"cosseno": math.cos,
                               "tan": math.tan, "exp": math.exp, "log": math.log,"ln": math.log,
                               "sqrt": math.sqrt, "pi": math.pi, "e": math.e})
    
    h = (b - a) / n
    soma = 0
    for i in range(n):
        xi = a + (i + 0.5) * h
        soma += f(xi)
    return soma * h


if __name__ == "__main__":
    funcao = input("Digite a função em termos de f(x): (ex: sin(x), x**2, exp(x)): ")
    a = float(input("Digite o limite inferior a: "))
    b = float(input("Digite o limite superior b: "))

    resultado = integral(funcao, a, b) 
    print(f"\nIntegral de {funcao} de {a} a {b} ≈ {resultado}")
