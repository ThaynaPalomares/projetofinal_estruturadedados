import heapq

class Grafo:
    def __init__(self):
        self.adjacencias = {}

    def adicionar_aresta(self, cidade1, cidade2, distancia):
        if cidade1 not in self.adjacencias:
            self.adjacencias[cidade1] = []
        if cidade2 not in self.adjacencias:
            self.adjacencias[cidade2] = []

        self.adjacencias[cidade1].append((cidade2, distancia))
        self.adjacencias[cidade2].append((cidade1, distancia))

    def dijkstra(self, origem, destino):
        fila = [(0, origem, [origem])]
        visitados = set()

        while fila:
            distancia_atual, cidade_atual, caminho = heapq.heappop(fila)

            if cidade_atual in visitados:
                continue

            visitados.add(cidade_atual)

            if cidade_atual == destino:
                return distancia_atual, caminho

            for vizinho, peso in self.adjacencias.get(cidade_atual, []):
                if vizinho not in visitados:
                    heapq.heappush(
                        fila,
                        (distancia_atual + peso, vizinho, caminho + [vizinho])
                    )

        return float("inf"), []