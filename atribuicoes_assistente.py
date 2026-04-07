def menor_distancia_para_pessoa(lista, grafo, nome):
    pessoa = lista.buscar_por_nome(nome)
    if not pessoa:
        return False, "Pessoa não encontrada."

    distancia, caminho = grafo.dijkstra("Guarujá", pessoa.cidade)

    if not caminho or distancia == float("inf"):
        return False, f"Não foi encontrado caminho entre Guarujá e {pessoa.cidade}."

    return True, (pessoa, caminho, distancia)


def menor_distancia_via_indaiatuba(lista, grafo, nome):
    pessoa = lista.buscar_por_nome(nome)
    if not pessoa:
        return False, "Pessoa não encontrada."

    dist1, cam1 = grafo.dijkstra("Guarujá", "Indaiatuba")
    dist2, cam2 = grafo.dijkstra("Indaiatuba", pessoa.cidade)

    if not cam1 or not cam2 or dist1 == float("inf") or dist2 == float("inf"):
        return False, f"Não foi encontrado caminho válido passando por Indaiatuba até {pessoa.cidade}."

    caminho_total = cam1 + cam2[1:]
    distancia_total = dist1 + dist2

    return True, (pessoa, caminho_total, distancia_total)


def cidade_mais_proxima_com_moradores(lista, grafo):
    pessoas = lista.para_lista()

    if not pessoas:
        return False, "Nenhuma pessoa cadastrada."

    cidades_com_moradores = {}
    for pessoa in pessoas:
        if pessoa.cidade not in cidades_com_moradores:
            cidades_com_moradores[pessoa.cidade] = []
        cidades_com_moradores[pessoa.cidade].append(pessoa)

    melhor_cidade = None
    melhor_distancia = float("inf")

    for cidade in cidades_com_moradores:
        distancia, caminho = grafo.dijkstra("Guarujá", cidade)

        if caminho and distancia < melhor_distancia:
            melhor_distancia = distancia
            melhor_cidade = cidade

    if melhor_cidade is None:
        return False, "Não foi encontrada nenhuma cidade acessível a partir de Guarujá."

    return True, (
        melhor_cidade,
        melhor_distancia,
        cidades_com_moradores[melhor_cidade]
    )