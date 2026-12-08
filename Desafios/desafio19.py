class Livro:
    def __init__(self, titulo, total_paginas):
        self.titulo = titulo
        self.total_paginas = total_paginas
        self.pagina_atual = 1
        self.finalizado = False

    def avancar_paginas(self, qtd=1):
        if self.finalizado:
            print(f"Você já terminou de ler '{self.titulo}'!")
            return

        self.pagina_atual += qtd
        if self.pagina_atual >= self.total_paginas:
            self.pagina_atual = self.total_paginas
            self.finalizado = True
            print(f"Página {self.pagina_atual}/{self.total_paginas} - Parabéns! Você chegou ao fim de '{self.titulo}'.")
        else:
            print(f"Lendo '{self.titulo}': você está na página {self.pagina_atual} de {self.total_paginas}.")

livro1 = Livro("Curso Intensivo de Python", 50)
livro1.avancar_paginas(20)
livro1.avancar_paginas(25)
livro1.avancar_paginas(10)
livro1.avancar_paginas(1)