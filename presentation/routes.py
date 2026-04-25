from flask import render_template, request, redirect

def init_routes(app, service):

    @app.route("/")
    def index():
        return render_template(
            "index.html",
            livros=service.listar_livros()
        )

    @app.route("/adicionar", methods=["POST"])
    def adicionar():
        titulo = request.form["titulo"]
        autor = request.form["autor"]

        service.adicionar_livro(titulo, autor)
        return redirect("/")

    @app.route("/reservar/<int:id>")
    def reservar(id):
        service.reservar_livro(id)
        return redirect("/")

    @app.route("/cancelar/<int:id>")
    def cancelar(id):
        service.cancelar_reserva(id)
        return redirect("/")

    @app.route("/remover/<int:id>")
    def remover(id):
        service.remover_livro(id)
        return redirect("/")