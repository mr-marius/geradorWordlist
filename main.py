#Importa biblioteca itertools
import itertools
from art import text2art


#Gera senhas
def gerar_senhas(string, tamanho, modo='aleatoria', palavra_fixa='', nome_arquivo='senhas.txt' ):
    tamanho_fixo = len(palavra_fixa)

    if tamanho_fixo > tamanho:
        print('Erro! A palavra fixa é maior que o tamanho da senha!')
        return

    tamanho_restante = tamanho - tamanho_fixo
    total = 0

    with open(nome_arquivo, 'w') as arquivo:
        #Salva arquivo
        def salvar(s):
            nonlocal total
            arquivo.write(s + '\n')
            total += 1

        #Gera combinações
        def gerar_combinacoes():
            return itertools.product(string, repeat=tamanho_restante)

        #verifica modo
        if modo == 'aleatoria':
            for p in itertools.product(string, repeat=tamanho):
                salvar(''.join(p))

        elif modo == 'prefixo':
            for p in gerar_combinacoes():
                senha = palavra_fixa + ''.join(p)
                salvar(senha)

        elif modo == 'sufixo':
            for p in gerar_combinacoes():
                senha = ''.join(p) + palavra_fixa
                salvar(senha)

        elif modo == 'contem':
            for i in range(tamanho - tamanho_fixo + 1):
                for p in itertools.product(string, repeat=tamanho - tamanho_fixo):
                    parte_aleatoria = list(p)
                    senha =  parte_aleatoria[:i] + list(palavra_fixa) + parte_aleatoria[i:]
                    salvar(''.join(senha))

        else:
            print("Modo inválido!")
            return

    print(f'\n{total} senhas salvas em: {nome_arquivo}!')

# === Interface  ==
print(text2art('Gerador de Wordlist', font='small'))
print('por Mr-marius\n'.center(90))

print('Escolha o modo para gerar as senhas\n'
      '1 - Senhas Aletórias\n'
      '2 - Começa com determinada palavra\n'
      '3 - Termina com determinada palavra\n'
      '4 - Contém um em qualquer parte')

opcao = input("Digite sua opção: ")

#Dicionário para mapear número para string de modo
modos = {
    '1': 'aleatoria',
    '2': 'prefixo',
    '3': 'sufixo',
    '4': 'contem'
}

modo = modos.get(opcao)

if not modo:
    print('Opção inválida!')

else:
    string = input('Digite os caracters que podem ser usados (ex: abc123): ')
    tamanho = int(input("Digite o tamanho total da senha: "))

    palavra_fixa = ''

    if modo != 'aleatoria':
        palavra_fixa = input('Digite a palavra fixa (prefixo, sufixo ou interna: ')

    nome_arquivo = input('Digite o nome do arquivo para salvar as senhas (ex: senhas.txt): ')
    gerar_senhas(string, tamanho, modo, palavra_fixa, nome_arquivo)