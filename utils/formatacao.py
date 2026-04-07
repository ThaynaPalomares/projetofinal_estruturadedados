def exibir_pessoa(pessoa):
    if pessoa is None:
        print("Pessoa não encontrada.")
    else:
        print("-----------------------------")
        print(pessoa)
        print("-----------------------------")

def exibir_caminho(caminho, distancia):
    if not caminho:
        print("Caminho não encontrado.")
    else:
        print(" -> ".join(caminho))
        print(f"Distância total: {distancia} km")