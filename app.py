from flask import Flask
from infrastructure.txt_repository import TxtRepository
from use_cases.livro_service import LivroService
from presentation.routes import init_routes

app = Flask(__name__)

repository = TxtRepository()
service = LivroService(repository)

init_routes(app, service)

if __name__ == "__main__":
    app.run(debug=True)