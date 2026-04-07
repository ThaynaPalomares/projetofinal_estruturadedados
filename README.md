# 📌 Projeto Final - Sistema de Cadastro de Reserva de Estudantes

## 🎯 Objetivo

Desenvolver um sistema para gerenciamento de uma lista de espera de estudantes, utilizando estruturas de dados clássicas: lista encadeada, árvore binária de busca e grafo.

O sistema simula o fluxo de três perfis de usuários:
- Secretário(a)
- Diretor(a)
- Assistente

---

## 🧠 Estruturas de Dados Utilizadas

- Lista Encadeada Simples → cadastro inicial (Secretário)
- Árvore Binária de Busca (BST) → operações do Diretor
- Grafo Ponderado Não-Direcionado → cálculo de distâncias (Assistente)

---

## ⚙️ Funcionalidades

### 👤 Secretário(a)
- Cadastrar pessoa (nome, idade, telefone)
- Atribuição automática de cidade (via CSV)
- Consultar pessoa por nome
- Contar pessoas cadastradas

---

### 🧑‍💼 Diretor(a)
- Editar dados (nome, idade, telefone)
- Remover pessoa
- Buscar primeiro nome em ordem alfabética
- Buscar último nome em ordem alfabética

---

### 🚗 Assistente
- Calcular menor caminho (Guarujá → pessoa)
- Calcular caminho passando por Indaiatuba
- Encontrar cidade mais próxima com moradores cadastrados

---

## 📂 Estrutura do Projeto
projeto/
│
├── main.py
├── atribuicoes_secretario.py
├── atribuicoes_diretor.py
├── atribuicoes_assistente.py
│
├── estruturas/
│ ├── lista_encadeada.py
│ ├── arvore_bst.py
│ ├── grafo.py
│
├── leitor_csv.py
├── cidades_vizinhas.csv


---

## ▶️ Como Executar

1. Certifique-se de ter o Python instalado (versão 3.x)
2. Abra o terminal na pasta do projeto
3. Execute o comando: python main.py

4. Utilize o menu interativo no terminal

---

## ✅ Validações Implementadas

- Impede cadastro de nomes duplicados
- Trata busca por pessoas inexistentes
- Valida opções inválidas de menu
- Confirma exclusão de registros
- Trata lista vazia

---

## 📊 Observações Técnicas

- A lista encadeada é utilizada exclusivamente pelo secretário
- A árvore binária é gerada a partir da lista para uso do diretor
- O grafo é carregado a partir do arquivo CSV
- O algoritmo de Dijkstra é utilizado para cálculo de menor caminho

---

## 👩‍💻 Autora

Thayna Palomares
