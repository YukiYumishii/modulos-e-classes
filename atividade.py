class Personagem:
    def __init__(self, nome, genero, classe, subclasse, arma):
        self.nome = nome
        self.genero = genero
        self.classe = classe
        self.subclasse = subclasse
        self.arma = arma

    def alterar_arma(self, nova_arma):
        self.arma = nova_arma

    def alterar_nome(self, novo_nome):
        self.nome = novo_nome

    def alterar_genero(self, novo_genero):
        self.genero = novo_genero

    def alterar_classe(self, nova_classe):
        self.classe = nova_classe

    def alterar_subclasse(self, nova_subclasse):
        self.subclasse = nova_subclasse

    def exibir_informacoes(self):
        return (f"Nome: {self.nome}\nGênero: {self.genero}\nClasse: {self.classe}\n"
                f"Subclasse: {self.subclasse}\nArma: {self.arma}")


class PersonagemManager:
    def __init__(self):
        self.personagens = []

    def adicionar_personagem(self, personagem):
        self.personagens.append(personagem)

    def remover_personagem(self, nome):
        for p in self.personagens:
            if p.nome == nome:
                self.personagens.remove(p)
                return True
        return False

    def listar_personagens(self):
        return [p.exibir_informacoes() for p in self.personagens]

    def buscar_personagem(self, nome):
        for p in self.personagens:
            if p.nome == nome:
                return p
        return None
