from flask import Blueprint
import controllers.usuario_controller as uc

# Criando o Blueprint de Usuários
usuario_bp = Blueprint('usuario_bp', __name__)

@usuario_bp.route('/usuarios', methods=['GET'])
def listar_usuarios():
    return uc.listar_usuarios()

@usuario_bp.route('/usuarios', methods=['POST'])
def criar_usuario():
    return uc.criar_usuario()

@usuario_bp.route('/usuarios/<int:id>', methods=['PUT'])
def atualizar_usuario(id):
    return uc.atualizar_usuario(id)

@usuario_bp.route('/usuarios/<int:id>', methods=['DELETE'])
def excluir_usuario(id):
    return uc.excluir_usuario(id)

@usuario_bp.route('/usuarios/<int:id>/chamados', methods=['GET'])
def listar_chamados_usuario(id):
    return uc.listar_chamados_usuario(id)