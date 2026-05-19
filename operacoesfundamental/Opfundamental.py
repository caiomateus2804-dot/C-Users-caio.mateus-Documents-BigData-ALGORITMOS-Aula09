from operacoesfundamental.Opfundamental  import dobro, triplo, quadrado  

import random
import os

def soma(a,b):
    return a + b



def subtração(a, b):
    return a - b

def multiplicação(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return 'Operação inválida'

    return a / b



# incio 
# os.system('cls')


# n1 = float(input('Informe o numero:'))
# n2 = float(input('Informe outro número:'))

n1 = random.randint(1, 10)
n2 = random.randint(1, 10)

print('\nEscolha uma opção:')
print('[1] - soma')
print('[2] - Subtrair')
print('[3] - Multiplicar')
print('[4] - Dividir')

print(f'Primeiro Número: {n1}')
print(f'Seguno Número: {n2}')
opcao = int(input('Opçao escolhida'))
match opcao:
    case 1:
        print('\nsoma')
        print(f'Resultado: {soma(n1, n2)}')
    case 2:
        ('\nsubtração')   
        print(f'Resultado: {subtração(n1, n2)}')
    case 3:
        ('\nmultiplicação')   
        print(f'Resultado: {multiplicação(n1, n2)}')
    case 4:
        ('\nDividir')     
        print(f'Resultado: {dividir(n1, n2)}')

        print('Opção inválida! ')