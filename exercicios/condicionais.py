def verificador_par_ou_impar():
    numero_escolhido = int(input("Escolha um número para verificarmos se é par ou ímpar:"))
    if numero_escolhido % 2 == 0:
        print(f"Você escolheu {numero_escolhido} que é par.")
    else:
        print(f"Você escolheu {numero_escolhido} que é ímpar.")

def verificador_faixa_etaria():
    idade_escolhida = int(input("Digite sua idade para verificarmos sua faixa etária: "))
    if idade_escolhida <= 12:
        print(f'Você tem {idade_escolhida} e é considerada uma crainça')
    elif idade_escolhida >= 13 and idade_escolhida <= 18:
        print(f'Você tem {idade_escolhida} e é considerado um adolescente')
    else:
        print(f'Você tem {idade_escolhida} e é considerado um adulto')

def verificador_usuario_senha():
    usuario_correto = "iandrade.05"
    senha_correta = "123456"
    usuario_coletado = input("Digite seu usuário para sabermos se está correto: ")
    senha_coletada = input("Digite sua senha para sabermos se está correta: ")
    if usuario_coletado == usuario_correto and senha_coletada == senha_correta:
        print("Acesso permitido!")
    elif usuario_coletado == usuario_correto and senha_coletada !=  senha_correta:
        print('Acesso negado, senha incorreta!')
    elif usuario_coletado != usuario_correto and senha_coletada == senha_correta:
        print('Acesso engado, usuário incorreto!')
    else:
        print("Acesso negado!")

def verificador_quadrante():

    ponto_x = float(input('Digite a coordenada X: '))
    ponto_y = float(input('Digite a coordenada Y: '))
    print('Iremos verificar em qual quadrante está:')
    if ponto_x > 0 and ponto_y > 0:
        print(f'Você escolheu {ponto_x},{ponto_y} e está no primeiro quadrante.')
    elif ponto_x < 0 and ponto_y > 0:
        print(f'Você escolheu {ponto_x},{ponto_y} e está no segundo quadrante.')
    elif ponto_x < 0 and ponto_y < 0:
        print(f'Você escolheu {ponto_x},{ponto_y} e está no terceiro quadrante')
    elif ponto_x > 0 and ponto_y < 0:
        print(f'Você escolheu {ponto_x},{ponto_y} e está no quarto quadrante.')
    else:
        print(f'Você escolheu {ponto_x},{ponto_y} e está está localizado no eixo ou origem')


def main():
    verificador_par_ou_impar()
    verificador_faixa_etaria()
    verificador_usuario_senha()
    verificador_quadrante()

if __name__ == '__main__':
    main()
