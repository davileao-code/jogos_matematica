from random import randint

print(f'{10*'='} ADIVINHE O NÚMERO {10*'='}\nVocê tem 5 tentativas')

# num_max = int(input('Escolha até qual número você deseja adivinhar: '))
number_max = 100
tentativas = 5
aleatório = randint(1, number_max)
while True:   
    try:
        escolha = int(input(f'Qual número você escolhe de 1 a {number_max}? '))
    except Exception as n:
            print('OCORREU ALGUM ERRO: ', n)
            continue

    if escolha == aleatório:
        print('Parabéns. Você acertou.')
        break

    else:
        tentativas -= 1
        if escolha > aleatório and tentativas > 0:
            print('Você errou, tente um número menor.')
            print(f'Restam {tentativas} tentativas!')
        elif escolha < aleatório and tentativas > 0:
            print('Você errou, tente um número maior.')
            print(f'Restam {tentativas} tentativas!')
        else:
            print(f"Você perdeu! O número correto era {aleatório}")

    if tentativas == 0:
        break

        

