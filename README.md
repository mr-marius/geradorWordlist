# Gerador de Wordlist

Um script em **Python** para gerar listas de senhas (wordlists) personalizadas, com suporte a diferentes modos: aleatório, prefixo, sufixo e contendo uma palavra específica em qualquer posição.  

Feito para **testes de segurança**, **pentests** ou para **uso educativo**.

---

##  Funcionalidades

- **Modos de geração:**
  1. **Aleatória** – Gera todas as combinações possíveis.
  2. **Prefixo** – Todas as senhas começam com uma palavra fixa.
  3. **Sufixo** – Todas as senhas terminam com uma palavra fixa.
  4. **Contém** – A palavra fixa aparece em qualquer posição.

- **Personalização**:
  - Escolha dos caracteres permitidos.
  - Definição do tamanho total da senha.
  - Nome do arquivo de saída personalizável.

- **Interface simples no terminal**.

---

##  Requisitos

Antes de executar, instale as dependências:
```bash
pip install art
```

---

##  Uso

1. Clone ou baixe o repositório:
```bash
git clone https://github.com/seuusuario/gerador-wordlist.git
cd gerador-wordlist
```

2. Execute o script:
```bash
python main.py
```

3. Escolha o modo de geração e siga as instruções no terminal.

---

##  Exemplo de execução

```text

Escolha o modo para gerar as senhas
1 - Senhas Aleatórias
2 - Começa com determinada palavra
3 - Termina com determinada palavra
4 - Contém em qualquer parte
```

---

## Aviso Legal

Este projeto foi criado **apenas para fins educacionais e de teste de segurança autorizados**.  
O uso indevido desta ferramenta é de responsabilidade do usuário.

---

## Licença

Este projeto está sob a licença MIT.  
Sinta-se livre para usar e modificar.