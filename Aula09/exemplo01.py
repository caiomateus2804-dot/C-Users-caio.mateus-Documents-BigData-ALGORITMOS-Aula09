import random
import os

def dobro(n):
    d = n * 2
    return d


def triplo(n):
    t = n * 3
    return t


def quadrado(n):
    q = n ** 2
    return q


def metade(n):
    m = n / 2
    return m 

#inicio

num = int(input('Informe o número: '))


print('\n #### MENU DE OPÇÕES ####')
print(30* "=")

print('1 - Dobro\n2 - Triplo\n3 - Quadrado,\n4- metade')
opcao = int(input('\nInforme a sua opção: '))

match opcao:
    case 1:
        resultado = dobro(num)
    case 2:
       resultado = triplo(num)
    case 3:
       resultado = quadrado(num)
    case 4:
        resultado = metade(num)   
    case _:
        print('Opção invalida')

print(f'Resultado: {resultado}')








#restuado_dobro = dobro(num)
#restuado_triplo = triplo(num)
#restuado_quadrado = quadrado(num)

#print(f'Dobro: {restuado_dobro}')
#print(f'Triplo: {restuado_triplo}')
#print(f'Quadrado: {restuado_quadrado}')
