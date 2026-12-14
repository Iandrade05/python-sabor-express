from datetime import date

try:
    import msvcrt  # Windows: permite ler qualquer tecla
except ImportError:
    msvcrt = None


def aguardar_tecla():
    print('\nPressione qualquer tecla para voltar ao menu principal...')
    if msvcrt:
        msvcrt.getch()
    else:
        input()  # fora do Windows, usa Enter
    print()


def exibir_nome_app():
    print('Teste de listas!')


def opcoes_de_menu():
    print('Bem vindo ao menu de exercícios!')
    print('1.Primeiro Exercício (Lista de números escolhidos/Lista com quatro nomes/Ano nascimento + ano atual.)')
    print('2.Lista utilizando loop para percorrer todos elementos.')
    print('3.Um loop for para calcular a soma dos números ímpares de 1 a 10.')
    print('4.Um loop for para imprimir os números de 1 a 10 em ordem decrescente.')
    print('5.Tabuada do número escolhido(Até 10).')
    print('6.Soma de todos números de uma lista de 5 números.')
    print('7.Média de uma lista.')
    print('0.Sair.')

    opcao_escolhida = int(input('Qual exercício de hoje:'))
    print(f'Você escolheu o exercício {opcao_escolhida}!')
    return opcao_escolhida


def ler_numeros(quantidade):
    lista_numeros = []
    for i in range(quantidade):
        numero = int(input('Digite um número:\n'))
        lista_numeros.append(numero)
        print(f'Você digitou o número {numero} e ele foi adicionado a lista de números.')
    return lista_numeros


def lista_com_numeros():
    lista_numeros = ler_numeros(10)
    print(f'Os números digitados foram: {lista_numeros}')


def lista_com_nomes():
    lista_quatro_nomes = []
    for i in range(4):
        nome = input('Digite um nome:\n')
        lista_quatro_nomes.append(nome)
        print(f'O nome {nome} foi adicionado na lista!')
    print(f'A lista final ficou {lista_quatro_nomes}!')


def data_nascimento_data_atual():
    lista_data = []
    ano_atual = date.today().year
    data_nasc = int(input('Digite em que ano você nasceu:\n'))
    lista_data.append(data_nasc)
    lista_data.append(ano_atual)
    idade = ano_atual - data_nasc
    print(f'Você nasceu em {data_nasc} e o ano atual é {ano_atual}, ou seja, você tem {idade} anos!')


def lista_percorrendo_loop():
    lista_numeros = ler_numeros(10)
    print(f'Os números digitados foram: {lista_numeros}')
    print('Agora iremos percorrer a lista de números:')
    for numero in lista_numeros:
        print(f'O número {numero} está na lista!')


def soma_impares():
    soma = 0
    for i in range(1, 11):
        if i % 2 != 0:
            soma += i
    print(f'A soma dos números ímpares de 1 a 10 é {soma}')


def contagem_decrescente():
    for i in range(10, 0, -1):
        print(i)


def tabuada():
    numero = int(input('Digite um número:\n'))
    for i in range(1, 11):
        print(f'{numero} x {i} = {numero * i}')


def soma_lista():
    lista = ler_numeros(5)
    print(f'A soma dos números é {sum(lista)}')


def media_lista():
    lista = ler_numeros(5)
    media = sum(lista) / len(lista)
    print(f'A média dos números é {media:.2f}')


def selecionar_exercicio(opcao_escolhida):
    if opcao_escolhida == 1:
        lista_com_numeros()
        lista_com_nomes()
        data_nascimento_data_atual()
    elif opcao_escolhida == 2:
        lista_percorrendo_loop()
    elif opcao_escolhida == 3:
        soma_impares()
    elif opcao_escolhida == 4:
        contagem_decrescente()
    elif opcao_escolhida == 5:
        tabuada()
    elif opcao_escolhida == 6:
        soma_lista()
    elif opcao_escolhida == 7:
        media_lista()
    else:
        print('Opção inválida! Escolha um número de 1 a 7.')


def main():
    exibir_nome_app()
    while True:
        opcao = opcoes_de_menu()
        if opcao == 0:
            print('Até a próxima!')
            break
        selecionar_exercicio(opcao)
        aguardar_tecla()


if __name__ == '__main__':
    main()
