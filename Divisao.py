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


casos_de_teste = [
    (10, 2),
    (10, -2),
    (10, 0),
    (7, 3),
    (0, 0),
    (10, 'a'),
    ('a', 2),
    ('a', 'b'),
    (-3, -3),
    (5.5, 2.2),
    (5, 2.5),
    (5.5, 0)
]


for a, b in casos_de_teste:
    print(f"Divisão de {a} por {b}: {dividir(a, b)}")