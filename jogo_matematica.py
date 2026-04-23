from random import randint
# from time import sleep

def difficulty (choice):
    if choice == 1:
        parametros = [1, 5]
    elif choice == 2:
        parametros = [6, 10]
    elif choice == 3:
        parametros = [11, 20]
    return parametros

def number_random(n1, n2):
    number_1 = randint(n1, n2)
    number_2 = randint(n1, n2)
    list_random = [number_1, number_2]
    return list_random

print('JOGO DE PERGUNTAS E RESPOSTAS MATEMÁTICAS')
print('Regras: 3 tentativas\n')
print('## Níveis de dificuldade ##\n1 - Fácil\n2 - Médio\n3 - Difícil\n')

pontos = 0
erros = 3
lista_calculos = []
repetir = True
while erros > 0:

    sobrescrever = False  
    try:
        if repetir:
            nivel = difficulty(int(input('VOCÊ DESEJA QUAL NÍVEL? ')))
            nx, ny = nivel
            repetir = False

    except Exception as erro:
        print('Ocorreu um erro: ', erro)
        continue


    else:
        number_1, number_2 = number_random(nx, ny)

        for x in lista_calculos:
            a, b = x
            if (number_1 == a and number_2 == b) or (number_2 == a and number_1 ==b):
                sobrescrever = True
                break
            
        if sobrescrever:
            continue
        lista_temporaria = [number_1, number_2]
        lista_calculos.append(lista_temporaria)

        calculo = number_1 * number_2

    try:
        resposta = int(input(f'Quanto é {number_1} x {number_2} ? '))

    except Exception as erro:
        print('Ocorreu um erro: ', erro)
        continue

    else:
        if calculo == int(resposta):
            resultado = 'Parabens, você acertou!!!'
            pontos += 1
        else:
            erros -= 1
            if erros != 0:
                resultado = f'Resposta incorreta! A resposta seria {calculo}\nRestam apenas {erros} chances'
            else:
                resultado = f'Resposta incorreta! A resposta seria {calculo}\nVOCÊ PERDEU'
            
        print(f'{resultado}\n')
        if pontos == 10:
            print('Parabêns! Você ganhou!')
            break


print(f'Você acertou {pontos} perguntas ^^ ')