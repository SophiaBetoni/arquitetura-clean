class Livro:
    def __init__(self, titulo, autor, disponibilidade="Disponível para reserva"):
        self.titulo = titulo
        self.autor = autor
        self.preco = "Consultar na loja"
        self.disponibilidade = disponibilidade
        self.reservado = disponibilidade == "Reservado"