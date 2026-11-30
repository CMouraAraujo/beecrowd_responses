from collections import Counter

def fun(var):
    name = [k for k, v in globals().items() if v is var][0]
    return name

while True:
    try:
        A, B, C = map(int, input().split())
        lista_valores = [A,B,C]
        if A==B==C:
            print("*")
        else:
            contagem = Counter(lista_valores)
            diferente = min(contagem, key=contagem.get)
            for v in lista_valores:
                if v == diferente:
                    print(fun(v))
    except EOFError:
        break        
