from decimal import Decimal, getcontext
import math

getcontext().prec = 2

folhas = [10, 9, 8, 7, 6, 5, 4]

def folhaIdeal(l2):
    ideais = []
    best = 0
    aux = 0

    for folha in folhas:
        if not folha % l2:
            ideais.append(folha)
    for item in ideais:
        s = item / l2
        if s > aux:
            best = item
        aux = s
    return best

def quantoFolha(l1):
    s = Decimal(str(l1)) / Decimal('0.20')
    return int(s)

def total(l2, quantasfolhas, folhaideal):
    s = quantasfolhas / (folhaideal / l2)
    return s

print('Folhas de forros: 10, 9, 8, 7, 6, 5, 4')

while True:
    print('*' * 15)
    print('Calculador de forro')
    print('A parede principal e aquela que esta a porta')

    l1 =float(input('Parede principal:').replace(',', '.'))
    l2 = float(input('Parede segundaria:').replace(',', '.'))

    if l1 > 10:
        print('Nescessario emenda no forro...')
        l1 = math.ceil(l1 / 2)

    folhaideal = folhaIdeal(l1)
    if folhaideal == 0:
        folhaideal = folhaIdeal(math.ceil(l1))
    quantidadef = quantoFolha(l2)
    resultado = total(l1, quantidadef, folhaideal)

    print(f'Quantidade de folhas: {quantidadef}\nFolha ideal: {folhaideal}\nVocê precisa de {math.ceil(resultado)} de {folhaideal}m')
    print('*' * 15)

