

dicionario = {
    'nome': 'João',
    'idade': 30,
    'cidade': 'São Paulo'
}


dicionario['idade'] = 31


dicionario['profissao'] = 'Engenheiro'


del dicionario['cidade']

quadrados = {i: i**2 for i in range(1, 6)}


chave_especifica = 'nome'
if chave_especifica in dicionario:
    print(f"A chave '{chave_especifica}' existe no dicionário.")

frase = "O rato roeu a roupa do rei de Roma"
palavras = frase.split()
frequencia = {}
for palavra in palavras:
    if palavra in frequencia:
        frequencia[palavra] += 1
    else:
        frequencia[palavra] = 1
print(frequencia)


