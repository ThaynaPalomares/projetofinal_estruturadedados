import csv
import random
from estruturas.grafo import Grafo


def carregar_cidades(caminho_arquivo):
    cidades = set()

    with open(caminho_arquivo, "r", encoding="utf-8-sig") as arquivo:
        leitor = csv.reader(arquivo, delimiter=';')

        for linha in leitor:
            if not linha or len(linha) < 2:
                continue

            cidade1 = linha[0].strip()
            cidade2 = linha[1].strip()

            if not cidade1 or not cidade2:
                continue

            if cidade1.lower() == "cidade1" or cidade2.lower() == "cidade2":
                continue

            cidades.add(cidade1)
            cidades.add(cidade2)

    return list(cidades)


def sortear_cidade(lista_cidades):
    return random.choice(lista_cidades)


def carregar_grafo(caminho_arquivo):
    grafo = Grafo()

    with open(caminho_arquivo, "r", encoding="utf-8-sig") as arquivo:
        leitor = csv.reader(arquivo, delimiter=';')

        for linha in leitor:
            if not linha or len(linha) < 3:
                continue

            cidade1 = linha[0].strip()
            cidade2 = linha[1].strip()
            distancia_texto = linha[2].strip()

            if not cidade1 or not cidade2 or not distancia_texto:
                continue

            if (
                cidade1.lower() == "cidade1"
                or cidade2.lower() == "cidade2"
                or distancia_texto.lower() == "distancia"
            ):
                continue

            try:
                distancia = int(distancia_texto)
            except ValueError:
                continue

            grafo.adicionar_aresta(cidade1, cidade2, distancia)

    return grafo