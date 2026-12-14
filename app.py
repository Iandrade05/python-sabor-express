import os

restaurantes = [
    {'nome': 'Pizza', 'categoria': 'Italiana', 'ativo': False},
    {'nome': 'Sushi', 'categoria': 'Japonesa', 'ativo': True},
    {'nome': 'Hamburguer', 'categoria': 'Fast Food', 'ativo': False},
]


def limpar_tela():
    """Limpa o terminal de forma compatível com Windows e sistemas Unix."""
    os.system('cls' if os.name == 'nt' else 'clear')


def exibir_nome_app():
    """Exibe o nome do programa."""
    print('𝚂𝚊𝚋𝚘𝚛 𝙴𝚡𝚙𝚛𝚎𝚜𝚜\n')


def exibir_opcao():
    """Exibe as opções do programa."""
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Sair')


def finalizar_app():
    """Exibe a mensagem de encerramento do programa."""
    exibir_subtitulo('Finalizando app.')


def pausar_e_continuar():
    """Aguarda interação do usuário antes de voltar ao menu."""
    input('\nDigite uma tecla para voltar ao menu: ')


def opcao_invalida():
    """Exibe uma mensagem de opção inválida e aguarda o retorno."""
    print('Opção inválida!')
    pausar_e_continuar()


def exibir_subtitulo(texto):
    """Limpa a tela e exibe um subtítulo."""
    limpar_tela()
    print(texto)
    print()


def cadastrar_novo_restaurante():
    """Cadastra um novo restaurante na lista em memória."""
    exibir_subtitulo('Cadastro de novos restaurantes:')

    nome_do_restaurante = input('Digite o nome do restaurante: ').strip()
    categoria = input(f'Digite a categoria do restaurante {nome_do_restaurante}: ').strip()

    if not nome_do_restaurante or not categoria:
        print('Nome e categoria não podem ficar vazios.')
        pausar_e_continuar()
        return

    dados_do_restaurante = {
        'nome': nome_do_restaurante,
        'categoria': categoria,
        'ativo': False,
    }
    restaurantes.append(dados_do_restaurante)

    print(f'\nO restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    pausar_e_continuar()


def listar_restaurantes():
    """Lista todos os restaurantes cadastrados."""
    exibir_subtitulo('Listando restaurantes:')

    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        nome_categoria = restaurante['categoria']
        estado = 'Ativado' if restaurante['ativo'] else 'Desativado'
        print(f'- {nome_restaurante} | Categoria: {nome_categoria} | Estado: {estado}')

    pausar_e_continuar()


def alterar_estado_restaurante():
    """Alterna o estado (ativo/inativo) de um restaurante pelo nome."""
    exibir_subtitulo('Alterando estado do restaurante:')

    nome_do_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ').strip()

    for restaurante in restaurantes:
        if restaurante['nome'].lower() == nome_do_restaurante.lower():
            restaurante['ativo'] = not restaurante['ativo']
            estado = 'ativo' if restaurante['ativo'] else 'inativo'
            print(f'\nO restaurante {restaurante["nome"]} agora está {estado}.')
            break
    else:
        print(f'\nO restaurante "{nome_do_restaurante}" não foi encontrado.')

    pausar_e_continuar()


def main():
    """Loop principal do programa."""
    while True:
        limpar_tela()
        exibir_nome_app()
        exibir_opcao()

        try:
            escolha = int(input('\nEscolha uma opção: '))
        except ValueError:
            opcao_invalida()
            continue

        if escolha == 1:
            cadastrar_novo_restaurante()
        elif escolha == 2:
            listar_restaurantes()
        elif escolha == 3:
            alterar_estado_restaurante()
        elif escolha == 4:
            finalizar_app()
            break
        else:
            opcao_invalida()


if __name__ == '__main__':
    main()
