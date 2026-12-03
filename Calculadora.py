## Calculadora  de terminal

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b


while True:
    try:
        numero_um = float(input("Digite o primeiro numero: "))
        numero_dois = float(input("Digite o segundo numero: "))
        operacao = input("Digite a operação (+, - , *, /): ")
    except ValueError:
        print("Digite apenas números")
        continue

    if operacao == "+":
        resultado = somar(numero_um, numero_dois)
        print("Resultado:", resultado)
    
    elif operacao == "-":
        resultado = subtrair(numero_um, numero_dois)
        print("Resultado:", resultado)
    
    elif operacao == "*":
        resultado = multiplicar(numero_um, numero_dois)
        print("Resultado:", resultado)
    
    elif operacao == "/":
        resultado = dividir(numero_um, numero_dois)
        if resultado is None:
            print("Não é possível dividir por zero")
        else:
            print("Resultado:", resultado)
    else:
        print("Operação invalida")

    continuar = input("Deseja continuar: (s/n): ")
    if continuar.lower() == "n":
        break
