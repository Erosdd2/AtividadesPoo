class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def mostrar_etiqueta(self):
        print("-" * 30)
        print(f"{self.nome.upper():^30}")
        print(f"{f'R$ {self.preco:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.'):^30}")
        print("-" * 30)

p1 = Produto("SSD 1TB Kingston", 349.90) #infelizmente o preço do SSD é ilusão XD
p2 = Produto("Mouse Sem Fio", 125.50)

p1.mostrar_etiqueta()
p2.mostrar_etiqueta()