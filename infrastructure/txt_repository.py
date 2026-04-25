from entities.livro import Livro
from interfaces.livro_repository_interface import LivroRepositoryInterface

class TxtRepository(LivroRepositoryInterface):

    def __init__(self):
        self.arquivo = "livros.txt"

    def listar(self):
        livros = []

        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                for linha in f:
                    dados = linha.strip().split(";")
                    if len(dados) == 3:
                        titulo, autor, disponibilidade = dados
                        livros.append(
                            Livro(titulo, autor, disponibilidade)
                        )
        except FileNotFoundError:
            pass

        return livros

    def salvar(self, livros):
        with open(self.arquivo, "w", encoding="utf-8") as f:
            for livro in livros:
                f.write(
                    f"{livro.titulo};{livro.autor};{livro.disponibilidade}\n"
                )