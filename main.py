from atividade import Personagem, PersonagemManager

def criar_personagem():
    nome = input("Nome: ")
    genero = input("Gênero: ")
    classe = input("Classe: ")
    subclasse = input("Subclasse: ")
    arma = input("Arma: ")
    return Personagem(nome, genero, classe, subclasse, arma)

def menu():
    manager = PersonagemManager()
    while True:
        print("\n=== MENU ===")
        print("1. Criar personagem")
        print("2. Listar personagens")
        print("3. Editar personagem")
        print("4. Remover personagem")
        print("5. Sair")
        
        opcao = input("Escolha: ")
        
        if opcao == "1":
            p = criar_personagem()
            manager.adicionar_personagem(p)
            print("Personagem criado com sucesso!")
        
        elif opcao == "2":
            personagens = manager.listar_personagens()
            if personagens:
                print("\n".join(personagens))
            else:
                print("Nenhum personagem cadastrado.")
        
        elif opcao == "3":
            nome = input("Digite o nome do personagem a editar: ")
            personagem = manager.buscar_personagem(nome)
            if personagem:
                print("O que deseja alterar?")
                print("1. Nome\n2. Gênero\n3. Classe\n4. Subclasse\n5. Arma")
                escolha = input("Escolha: ")
                if escolha == "1":
                    personagem.alterar_nome(input("Novo nome: "))
                elif escolha == "2":
                    personagem.alterar_genero(input("Novo gênero: "))
                elif escolha == "3":
                    personagem.alterar_classe(input("Nova classe: "))
                elif escolha == "4":
                    personagem.alterar_subclasse(input("Nova subclasse: "))
                elif escolha == "5":
                    personagem.alterar_arma(input("Nova arma: "))
                print("Personagem atualizado!")
            else:
                print("Personagem não encontrado.")
        
        elif opcao == "4":
            nome = input("Nome do personagem a remover: ")
            if manager.remover_personagem(nome):
                print("Personagem removido!")
            else:
                print("Personagem não encontrado.")
        
        elif opcao == "5":
            print("Saindo...")
            break
        
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
