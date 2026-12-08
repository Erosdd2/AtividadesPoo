class Gamer:
    def __init__(self, nome, nick, jogos_favoritos=None):
        self.nome = nome
        self.nick = nick
        self.jogos_favoritos = jogos_favoritos if jogos_favoritos is not None else []

    def adicionar_jogo(self, jogo):
        self.jogos_favoritos.append(jogo)

    def mostrar_ficha(self):
        print("FICHA DO GAMER")
        print(f"Nome : {self.nome}")
        print(f"Nick : @{self.nick}")
        print("Jogos Favoritos:")
        if self.jogos_favoritos:
            for jogo in self.jogos_favoritos:
                print(f"  {jogo}")
        else:
            print("  Nenhum jogo cadastrado.")

g1 = Gamer("Lucas Andrade", "LukzBR", ["God of War", "Elden Ring"])
g1.adicionar_jogo("Hollow Knight")
g1.mostrar_ficha()