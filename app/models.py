from datetime import datetime
from flask_login import UserMixin

from app import db


class Chamado(db.Model):

    __tablename__ = "chamados"

    # Identificador único
    id = db.Column(db.Integer, primary_key=True)

    # Relacionamento com usuário
    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey("usuarios.id"),
        nullable=True
    )

    usuario = db.relationship(
        "Usuario",
        back_populates="chamados"
    )

    # Dados do solicitante
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), nullable=False)

    # Informações do chamado
    categoria = db.Column(db.String(50), nullable=False)
    prioridade = db.Column(db.String(20), nullable=False)
    descricao = db.Column(db.Text, nullable=False)

    # Status do chamado
    status = db.Column(
        db.String(30),
        default="Aberto",
        nullable=False
    )

    # Data de criação
    data_abertura = db.Column(
        db.DateTime,
        default=datetime.now,
        nullable=False
    )


class Usuario(UserMixin, db.Model):

    __tablename__ = "usuarios"

    # Identificador único
    id = db.Column(db.Integer, primary_key=True)

    # Dados do usuário
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)

    # Senha criptografada
    senha = db.Column(db.String(255), nullable=False)

    # Tipo de usuário
    tipo = db.Column(
        db.String(20),
        default="usuario",
        nullable=False
    )

    # Relacionamento com chamados
    chamados = db.relationship(
        "Chamado",
        back_populates="usuario"
    )

    # Data de cadastro
    data_cadastro = db.Column(
        db.DateTime,
        default=datetime.now,
        nullable=False
    )