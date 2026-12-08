class Churrasco:
    def __init__(self, pessoas, consumo_por_pessoa=0.4, preco_kg=45.00):
        self.pessoas = pessoas
        self.consumo_por_pessoa = consumo_por_pessoa 
        self.preco_kg = preco_kg

    def calcular_churrasco(self):
        total_carne = self.pessoas * self.consumo_por_pessoa
        custo_total = total_carne * self.preco_kg
        preco_por_pessoa = custo_total / self.pessoas if self.pessoas > 0 else 0

        print("=" * 35)
        print(f"CHURRASCO PARA {self.pessoas} PESSOAS".center(35))
        print("=" * 35)
        print(f"Carne necessária : {total_carne:.2f} Kg")
        print(f"Custo total      : R$ {custo_total:.2f}")
        print(f"Valor por pessoa : R$ {preco_por_pessoa:.2f}")
        print("=" * 35)

churras = Churrasco(pessoas=12)
churras.calcular_churrasco()