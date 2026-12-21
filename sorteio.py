import random

aluno1 = int(input('Primeiro aluno: '))
aluno2 = int(input('Segundo aluno: '))
aluno3 = int(input('Terceiro aluno: '))
aluno4 = int(input('Quarto aluno: '))

lista = [aluno1, aluno2, aluno3, aluno4]

sorteado = random.choice(lista)

print('O aluno escolhido foi {}'.format(sorteado))