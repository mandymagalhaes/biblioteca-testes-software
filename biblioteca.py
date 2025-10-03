from livro import Livro

class Biblioteca:

    def __init__ (self):
        self.livros = []

    def adicionar_livro (self, livro):
        self.livros.append(livro)

    def emprestar_livro (self, titulo):
        for livro in self.livros:
            if livro.titulo == titulo and livro.disponivel:
                livro.disponivel = False
                return True
        return False

    def devolver_livro (self, titulo):
        for livro in self.livros:
            if livro.titulo == titulo and livro.disponivel:
                livro.disponivel = True
                return True
        return False
