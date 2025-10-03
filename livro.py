class Livro:

    def __init__ (self, titulo, autor, disponivel):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = bool(disponivel)
