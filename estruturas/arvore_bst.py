class NoArvore:
    def __init__(self, pessoa):
        self.pessoa = pessoa
        self.esquerda = None
        self.direita = None


class ArvoreBST:
    def __init__(self):
        self.raiz = None

    def inserir(self, pessoa):
        self.raiz = self._inserir(self.raiz, pessoa)

    def _inserir(self, no, pessoa):
        if no is None:
            return NoArvore(pessoa)

        if pessoa.nome.lower() < no.pessoa.nome.lower():
            no.esquerda = self._inserir(no.esquerda, pessoa)
        elif pessoa.nome.lower() > no.pessoa.nome.lower():
            no.direita = self._inserir(no.direita, pessoa)

        return no

    def buscar(self, nome):
        return self._buscar(self.raiz, nome)

    def _buscar(self, no, nome):
        if no is None:
            return None

        if nome.lower() == no.pessoa.nome.lower():
            return no.pessoa
        elif nome.lower() < no.pessoa.nome.lower():
            return self._buscar(no.esquerda, nome)
        else:
            return self._buscar(no.direita, nome)

    def menor(self):
        if self.raiz is None:
            return None

        atual = self.raiz
        while atual.esquerda:
            atual = atual.esquerda
        return atual.pessoa

    def maior(self):
        if self.raiz is None:
            return None

        atual = self.raiz
        while atual.direita:
            atual = atual.direita
        return atual.pessoa