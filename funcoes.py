# f(x) = y
# f(x) = 2x
# f(2) = 4
# f(5) = 10
#para uma determinada entrada, eu produzo uma saida
#como definimos uma funcao em python: def

def olaMundo():
    print('Olá, Mundo!')

def olaPessoa(nome):
    print(f'Olá, {nome}')

def dobro(numero):
    return numero * 2

def multiplicaDoisNumeros(a, b = 2): # O b = 2 significa que se você não passar o segundo número, ele usa 2 por padrão: multiplicaDoisNumeros(5)     # 5 * 2 = 10 (usou o padrão) | multiplicaDoisNumeros(5, 3)  # 5 * 3 = 15 (ignorou o padrão)
    """ Multiplica dois números """ #As """ """ são comentários de documentação — explicam o que a função faz.
    return a * b

x = 5 # Variável global (fora da função)
def soma():
    x = 10 # Variável local (dentro da função)
    print(x)
    return x + 1 
soma() # imprime 10 (o x local)
print(x) # imprime 10 (o x local)


#São dois x diferentes! O que está dentro da função não afeta o de fora:
#x global = 5  →  nunca muda
#x local  = 10 →  existe só dentro da função