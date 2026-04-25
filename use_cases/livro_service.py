class LivroService:

    def __init__(self, repository):
        self.repository = repository

    def listar_livros(self):
        return self.repository.listar()

    def adicionar_livro(self, titulo, autor):
        livros = self.repository.listar()
        livros.append(__import__("entities.livro").livro.Livro(titulo, autor))
        self.repository.salvar(livros)

    def reservar_livro(self, id):
        livros = self.repository.listar()
        if 0 <= id < len(livros):
            livros[id].disponibilidade = "Reservado"
            livros[id].reservado = True
        self.repository.salvar(livros)

    def cancelar_reserva(self, id):
        livros = self.repository.listar()
        if 0 <= id < len(livros):
            livros[id].disponibilidade = "Disponível para reserva"
            livros[id].reservado = False
        self.repository.salvar(livros)

    def remover_livro(self, id):
        livros = self.repository.listar()
        if 0 <= id < len(livros):
            livros.pop(id)
        self.repository.salvar(livros)