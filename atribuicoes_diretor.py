from estruturas.arvore_bst import ArvoreBST

def gerar_arvore(lista):
    arvore = ArvoreBST()
    for pessoa in lista.para_lista():
        arvore.inserir(pessoa)
    return arvore

def editar_pessoa(lista, nome_busca, campo, novo_valor):
    pessoa = lista.buscar_por_nome(nome_busca)

    if not pessoa:
        return False, "Pessoa não encontrada."

    if campo == 1:
        if lista.buscar_por_nome(novo_valor):
            return False, "Já existe uma pessoa com esse nome."
        pessoa.nome = novo_valor
    elif campo == 2:
        pessoa.idade = int(novo_valor)
    elif campo == 3:
        pessoa.telefone = novo_valor
    else:
        return False, "Opção inválida."

    return True, "Dados atualizados com sucesso."

def descadastrar_pessoa(lista, nome):
    pessoa = lista.buscar_por_nome(nome)
    if not pessoa:
        return False, "Pessoa não encontrada."

    removido = lista.remover(nome)
    if removido:
        return True, "Pessoa descadastrada com sucesso."
    return False, "Erro ao remover pessoa."

def obter_primeiro_nome(lista):
    arvore = gerar_arvore(lista)
    pessoa = arvore.menor()
    if pessoa:
        return True, pessoa
    return False, "Lista vazia."

def obter_ultimo_nome(lista):
    arvore = gerar_arvore(lista)
    pessoa = arvore.maior()
    if pessoa:
        return True, pessoa
    return False, "Lista vazia."