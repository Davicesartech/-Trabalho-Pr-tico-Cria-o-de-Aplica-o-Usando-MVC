from flask import Blueprint
import controllers.chamado_controller as cc

# Criando o Blueprint de Chamados
chamado_bp = Blueprint('chamado_bp', __name__)

@chamado_bp.route('/chamados', methods=['GET'])
def listar_chamados():
    return cc.listar_chamados()

@chamado_bp.route('/chamados', methods=['POST'])
def criar_chamado():
    return cc.criar_chamado()

@chamado_bp.route('/chamados/<int:id>', methods=['PUT'])
def atualizar_chamado(id):
    return cc.atualizar_chamado(id)

@chamado_bp.route('/chamados/<int:id>', methods=['DELETE'])
def excluir_chamado(id):
    return cc.excluir_chamado(id)

@chamado_bp.route('/chamados/<int:id>/iniciar', methods=['PATCH'])
def iniciar_chamado(id):
    return cc.iniciar_chamado(id)

@chamado_bp.route('/chamados/<int:id>/encerrar', methods=['PATCH'])
def encerrar_chamado(id):
    return cc.encerrar_chamado(id)

@chamado_bp.route('/chamados/abertos', methods=['GET'])
def listar_abertos():
    return cc.listar_abertos()

@chamado_bp.route('/chamados/prioridade/alta', methods=['GET'])
def listar_alta_prioridade():
    return cc.listar_alta_prioridade()

@chamado_bp.route('/estatisticas', methods=['GET'])
def obter_estatisticas():
    return cc.obter_estatisticas()