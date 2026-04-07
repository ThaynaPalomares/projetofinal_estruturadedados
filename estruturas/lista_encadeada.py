class NoLista:
    def __init__(self, pessoa):
        self.pessoa = pessoa
        self.proximo = None


class ListaEncadeada:
    def __init__(self):
        self.inicio = None

    def inserir(self, pessoa):
        if self.buscar_por_nome(pessoa.nome):
            return False

        novo = NoLista(pessoa)

        if self.inicio is None:
            self.inicio = novo
            return True

        atual = self.inicio
        while atual.proximo:
            atual = atual.proximo
        atual.proximo = novo
        return True

    def buscar_por_nome(self, nome):
        atual = self.inicio
        while atual:
            if atual.pessoa.nome.lower() == nome.lower():
                return atual.pessoa
            atual = atual.proximo
        return None

    def contar(self):
        total = 0
        atual = self.inicio
        while atual:
            total += 1
            atual = atual.proximo
        return total

    def remover(self, nome):
        atual = self.inicio
        anterior = None

        while atual:
            if atual.pessoa.nome.lower() == nome.lower():
                if anterior is None:
                    self.inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                return True
            anterior = atual
            atual = atual.proximo

        return False

    def para_lista(self):
        pessoas = []
        atual = self.inicio
        while atual:
            pessoas.append(atual.pessoa)
            atual = atual.proximo
        return pessoas