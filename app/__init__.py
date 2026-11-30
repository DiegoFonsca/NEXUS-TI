import os

from flask_wtf.csrf import CSRFProtect
from flask_login import LoginManager

from sqlalchemy.engine import URL
from dotenv import load_dotenv
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

csrf = CSRFProtect()

# Carrega as variáveis do arquivo .env
load_dotenv()

# Inicializa o SQLAlchemy
db = SQLAlchemy()
login_manager = LoginManager()


def create_app():
    app = Flask(__name__)
    csrf.init_app(app)

    # Configurações da aplicação
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    # Configuração do banco de dados PostgreSQL
    # Monta a conexão com o PostgreSQL
    database_url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url

    # Desativa notificações desnecessárias do SQLAlchemy
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Conecta o SQLAlchemy à aplicação Flask
    db.init_app(app)
    login_manager.init_app(app)

    login_manager.login_view = 'main.login'
    login_manager.login_message = 'Faça login para acessar esta página.'
    login_manager.login_message_category = 'error'   
    # Importa os modelos
    from app import models

    # Cria as tabelas no banco de dados
    with app.app_context():
        db.create_all()

    # Registra as rotas
    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app
@login_manager.user_loader
def load_user(user_id):
    from app.models import Usuario

    return db.session.get(Usuario, int(user_id))