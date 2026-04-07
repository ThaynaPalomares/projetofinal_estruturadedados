from estruturas.lista_encadeada import ListaEncadeada
from utils.leitor_csv import carregar_cidades, carregar_grafo
from utils.formatacao import exibir_pessoa, exibir_caminho

from atribuicoes_secretario import (
    cadastrar_pessoa,
    consultar_pessoa,
    contar_pessoas
)

from atribuicoes_diretor import (
    editar_pessoa,
    descadastrar_pessoa,
    obter_primeiro_nome,
    obter_ultimo_nome
)

from atribuicoes_assistente import (
    menor_distancia_para_pessoa,
    menor_distancia_via_indaiatuba,
    cidade_mais_proxima_com_moradores
)


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def ler_idade_valida():
    while True:
        idade = ler_inteiro("Idade: ")
        if idade > 0:
            return idade
        print("Idade inválida. Digite um valor maior que zero.")


def menu_secretario(lista, cidades):
    while True:
        print("\n===== MENU SECRETÁRIO(A) =====")
        print("1. Cadastrar pessoa")
        print("2. Consultar pessoa")
        print("3. Quantidade de pessoas cadastradas")
        print("4. Encerrar operações do secretário(a)")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- Cadastro de pessoa ---")
            nome = input("Nome: ").strip()

            if not nome:
                print("Nome inválido.")
                continue

            idade = ler_idade_valida()

            telefone = input("Telefone: ").strip()
            if not telefone:
                print("Telefone inválido.")
                continue

            sucesso, mensagem = cadastrar_pessoa(lista, nome, idade, telefone, cidades)
            print(mensagem)

        elif opcao == "2":
            print("\n--- Consulta de pessoa ---")
            nome = input("Digite o nome da pessoa: ").strip()

            if not nome:
                print("Nome inválido.")
                continue

            sucesso, resultado = consultar_pessoa(lista, nome)
            if sucesso:
                exibir_pessoa(resultado)
            else:
                print(resultado)

        elif opcao == "3":
            print("\n--- Quantidade de pessoas cadastradas ---")
            total = contar_pessoas(lista)
            print(f"Quantidade de pessoas cadastradas: {total}")

        elif opcao == "4":
            print("\nOperações do(a) secretário(a) encerradas.")
            print("Bem-vindo(a), diretor(a)!")
            break

        else:
            print("Opção inválida. Digite um valor entre 1 e 4.")


def menu_diretor(lista):
    while True:
        print("\n===== MENU DIRETOR(A) =====")
        print("1. Editar pessoa")
        print("2. Descadastrar pessoa")
        print("3. Exibir pessoa com primeiro nome em ordem alfabética")
        print("4. Exibir pessoa com último nome em ordem alfabética")
        print("5. Encerrar operações do diretor(a)")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- Editar pessoa ---")
            nome = input("Digite o nome da pessoa: ").strip()

            if not nome:
                print("Nome inválido.")
                continue

            pessoa = lista.buscar_por_nome(nome)
            if not pessoa:
                print("Pessoa não encontrada.")
                continue

            print("\nPessoa encontrada:")
            exibir_pessoa(pessoa)

            print("\nO que deseja alterar?")
            print("1. Nome")
            print("2. Idade")
            print("3. Telefone")

            try:
                campo = int(input("Escolha uma opção: ").strip())
            except ValueError:
                print("Opção inválida.")
                continue

            if campo == 1:
                novo_valor = input("Digite o novo nome: ").strip()
                if not novo_valor:
                    print("Nome inválido.")
                    continue
            elif campo == 2:
                while True:
                    novo_valor = ler_inteiro("Digite a nova idade: ")
                    if novo_valor > 0:
                        break
                    print("Idade inválida. Digite um valor maior que zero.")
            elif campo == 3:
                novo_valor = input("Digite o novo telefone: ").strip()
                if not novo_valor:
                    print("Telefone inválido.")
                    continue
            else:
                print("Opção inválida.")
                continue

            sucesso, mensagem = editar_pessoa(lista, nome, campo, novo_valor)
            print(mensagem)

        elif opcao == "2":
            print("\n--- Descadastrar pessoa ---")
            nome = input("Digite o nome da pessoa a ser descadastrada: ").strip()

            if not nome:
                print("Nome inválido.")
                continue

            pessoa = lista.buscar_por_nome(nome)
            if not pessoa:
                print("Pessoa não encontrada.")
                continue

            print("\nPessoa encontrada:")
            exibir_pessoa(pessoa)

            while True:
                confirmacao = input("Deseja realmente descadastrar essa pessoa? (S/N): ").strip().upper()

                if confirmacao == "S":
                    sucesso, mensagem = descadastrar_pessoa(lista, nome)
                    print(mensagem)
                    break
                elif confirmacao == "N":
                    print("Operação cancelada.")
                    break
                else:
                    print("Opção inválida. Digite apenas S ou N.")

        elif opcao == "3":
            print("\n--- Primeiro nome em ordem alfabética ---")
            sucesso, resultado = obter_primeiro_nome(lista)
            if sucesso:
                exibir_pessoa(resultado)
            else:
                print(resultado)

        elif opcao == "4":
            print("\n--- Último nome em ordem alfabética ---")
            sucesso, resultado = obter_ultimo_nome(lista)
            if sucesso:
                exibir_pessoa(resultado)
            else:
                print(resultado)

        elif opcao == "5":
            print("\nOperações do(a) diretor(a) encerradas.")
            print("Bem-vindo(a), assistente!")
            break

        else:
            print("Opção inválida. Digite um valor entre 1 e 5.")


def menu_assistente(lista, grafo):
    while True:
        print("\n===== MENU ASSISTENTE =====")
        print("1. Menor distância entre Guarujá e a cidade da pessoa")
        print("2. Menor distância entre Guarujá e a cidade da pessoa passando por Indaiatuba")
        print("3. Cidade mais próxima de Guarujá com moradores cadastrados")
        print("4. Finalizar programa")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n--- Menor distância até a cidade da pessoa ---")
            nome = input("Digite o nome da pessoa: ").strip()

            if not nome:
                print("Nome inválido.")
                continue

            sucesso, resultado = menor_distancia_para_pessoa(lista, grafo, nome)

            if sucesso:
                pessoa, caminho, distancia = resultado
                exibir_pessoa(pessoa)
                exibir_caminho(caminho, distancia)
            else:
                print(resultado)

        elif opcao == "2":
            print("\n--- Menor distância passando por Indaiatuba ---")
            nome = input("Digite o nome da pessoa: ").strip()

            if not nome:
                print("Nome inválido.")
                continue

            sucesso, resultado = menor_distancia_via_indaiatuba(lista, grafo, nome)

            if sucesso:
                pessoa, caminho, distancia = resultado
                exibir_pessoa(pessoa)
                exibir_caminho(caminho, distancia)
            else:
                print(resultado)

        elif opcao == "3":
            print("\n--- Cidade mais próxima de Guarujá com moradores cadastrados ---")
            sucesso, resultado = cidade_mais_proxima_com_moradores(lista, grafo)

            if sucesso:
                cidade, distancia, moradores = resultado
                print(f"Cidade mais próxima: {cidade}")
                print(f"Distância até Guarujá: {distancia} km")
                print("\nMoradores cadastrados nessa cidade:")

                for pessoa in moradores:
                    print("-" * 30)
                    print(pessoa)
            else:
                print(resultado)

        elif opcao == "4":
            print("\nPrograma finalizado.")
            break

        else:
            print("Opção inválida. Digite um valor entre 1 e 4.")


def main():
    try:
        lista = ListaEncadeada()
        cidades = carregar_cidades("cidades_vizinhas.csv")
        grafo = carregar_grafo("cidades_vizinhas.csv")

        if not cidades:
            print("Erro: nenhuma cidade foi carregada do arquivo CSV.")
            return

        if not grafo.adjacencias:
            print("Erro: o grafo não foi carregado corretamente do arquivo CSV.")
            return

    except FileNotFoundError:
        print("Erro: arquivo 'cidades_vizinhas.csv' não encontrado.")
        return
    except Exception as e:
        print(f"Erro ao carregar os dados iniciais: {e}")
        return

    print("Bem-vindo(a), secretário(a)!")
    menu_secretario(lista, cidades)
    menu_diretor(lista)
    menu_assistente(lista, grafo)


if __name__ == "__main__":
    main()