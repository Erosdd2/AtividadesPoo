class Funcionario:
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentar(self):
        print(f"Olá! Meu nome é {self.nome}, trabalho no setor de {self.setor} e meu cargo é {self.cargo}.")

f1 = Funcionario("Maria", "TI", "Analista de sistema")
f2 = Funcionario("Pedro", "Recursos Humanos", "Analista de RH")

f1.apresentar()
f2.apresentar()