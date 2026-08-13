from flask import Flask
from database import db
import os

from models.usuario import Usuario
from models.chamado import Chamado

import controllers.usuario_controller as uc
import controllers.chamado_controller as cc

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(BASE_DIR, 'helpdesk.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
with app.app_context():
    db.create_all()

@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    return uc.listar_usuarios()

@app.route('/usuarios', methods=['POST'])
def criar_usuario():
    return uc.criar_usuario()

@app.route('/usuarios/<int:id>', methods=['PUT'])
def atualizar_usuario(id):
    return uc.atualizar_usuario(id)

@app.route('/usuarios/<int:id>', methods=['DELETE'])
def excluir_usuario(id):
    return uc.excluir_usuario(id)

@app.route('/usuarios/<int:id>/chamados', methods=['GET'])
def listar_chamados_usuario(id):
    return uc.listar_chamados_usuario(id)

@app.route('/chamados', methods=['GET'])
def listar_chamados():
    return cc.listar_chamados()

@app.route('/chamados', methods=['POST'])
def criar_chamado():
    return cc.criar_chamado()

@app.route('/chamados/<int:id>', methods=['PUT'])
def atualizar_chamado(id):
    return cc.atualizar_chamado(id)

@app.route('/chamados/<int:id>', methods=['DELETE'])
def excluir_chamado(id):
    return cc.excluir_chamado(id)

@app.route('/chamados/<int:id>/iniciar', methods=['PATCH'])
def iniciar_chamado(id):
    return cc.iniciar_chamado(id)

@app.route('/chamados/<int:id>/encerrar', methods=['PATCH'])
def encerrar_chamado(id):
    return cc.encerrar_chamado(id)

@app.route('/chamados/abertos', methods=['GET'])
def listar_abertos():
    return cc.listar_abertos()

@app.route('/chamados/prioridade/alta', methods=['GET'])
def listar_alta_prioridade():
    return cc.listar_alta_prioridade()

@app.route('/estatisticas', methods=['GET'])
def obter_estatisticas():
    return cc.obter_estatisticas()

if __name__ == '__main__':
    app.run(debug=True)
