from estruturas.pessoa import Pessoa
from utils.leitor_csv import sortear_cidade

def cadastrar_pessoa(lista, nome, idade, telefone, cidades):
    if lista.buscar_por_nome(nome):
        return False, "Pessoa já cadastrada."

    cidade = sortear_cidade(cidades)
    pessoa = Pessoa(nome, idade, telefone, cidade)
    lista.inserir(pessoa)
    return True, f"Pessoa cadastrada com sucesso. Cidade atribuída: {cidade}"

def consultar_pessoa(lista, nome):
    pessoa = lista.buscar_por_nome(nome)
    if pessoa:
        return True, pessoa
    return False, "Pessoa não encontrada."

def contar_pessoas(lista):
    return lista.contar()