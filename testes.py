import pytest
from biblioteca import Livro, Biblioteca

# 1. Teste unitario

def teste_emprestar_livro():
    biblioteca = Biblioteca()
    livro = ("O Hobbit", "J.R.R. Tolkien")
    biblioteca.adicionar_livro(livro)

    estado = biblioteca.emprestar_livro("O Hobbit")
    assert estado is True
    assert livro.disponivel is False

# 2. Teste de integração: adicionar livros e emprestar
def test_integracao_adicionar_e_emprestar():
    biblioteca = Biblioteca()
    livro1 = Livro("O Hobbit", "J.R.R. Tolkien")
    livro2 = Livro("1984", "George Orwell")
    biblioteca.adicionar_livro(livro1)
    biblioteca.adicionar_livro(livro2)

    biblioteca.emprestar_livro("O Hobbit")

    assert livro1.disponivel is False
    assert livro2.disponivel is True


# 3. Teste de validação: só empresta se estiver disponível
def test_validacao_regra_disponibilidade():
    biblioteca = Biblioteca()
    livro = Livro("Harry Potter", "J.K. Rowling", disponivel=False)
    biblioteca.adicionar_livro(livro)

    estado = biblioteca.emprestar_livro("Harry Potter")
    assert estado is False
    assert livro.disponivel is False


# 4. Teste de sistema: fluxo completo
def test_fluxo_completo():
    biblioteca = Biblioteca()
    livro = Livro("O Senhor dos Anéis", "J.R.R. Tolkien")
    biblioteca.adicionar_livro(livro)

# emprestar
    assert biblioteca.emprestar_livro("O Senhor dos Anéis") is True
    assert livro.disponivel is False

# devolver
    assert biblioteca.devolver_livro("O Senhor dos Anéis") is True
    assert livro.disponivel is True

