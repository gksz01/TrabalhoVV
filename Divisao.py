print("Teste de divisão")

def dividir(a, b):
    try:
        resultado = a / b
    except ZeroDivisionError:
        return "Erro: Divisão por zero não é permitida."
    except TypeError:
        return "Erro: Tipos inválidos. Certifique-se de que ambos os argumentos são números."
    else:
        return resultado
    
print(("Divisão de 10 por 2:"),(dividir(10, 2)))
print(("Divisão de 10 por -2:"),(dividir(10, -2)))
print(("Divisão de 10 por 0:"),(dividir(10, 0)))
print(("Divisão de 7 por 3:"),(dividir(7, 3)))
print(("Divisão de 0 por 0:"),(dividir(0, 0)))
print(("Divisão de 10 por 'a':"),(dividir(10, 'a')))
print(("Divisão de a por 2:"),(dividir('a', 2)))
print(("Divisão de 'a' por 'b':"),(dividir('a', 'b')))
print(("Divisão de -3 por -3:"),(dividir(-3, -3)))
print(("Divisão de 5.5 por 2.2:"),(dividir(5.5, 2.2)))
print(("Divisão de 5 por 2.5:"),(dividir(5, 2.5)))
print(("Divisão de -5.5 por 0:"),(dividir(5.5, 0)))