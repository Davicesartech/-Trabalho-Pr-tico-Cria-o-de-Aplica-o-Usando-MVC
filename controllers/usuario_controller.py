from flask import jsonify, request
from services.usuario_service import UsuarioService
from services.chamado_service import ChamadoService

def listar_usuarios():
    usuarios = UsuarioService.listar_todos()
    lista_json = []
    for u in usuarios:
        lista_json.append({
            "id": u.id,
            "nome": u.nome,
            "email": u.email,
            "setor": u.setor
        })
    return jsonify(lista_json), 200

def criar_usuario():
    dados = request.get_json()
    try:
        u = UsuarioService.criar_usuario(dados)
        return jsonify({
            "id": u.id,
            "nome": u.nome,
            "email": u.email,
            "setor": u.setor
        }), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

def atualizar_usuario(id):
    dados = request.get_json()
    try:
        u = UsuarioService.atualizar_usuario(id, dados)
        if not u:
            return jsonify({"erro": "Usuário não encontrado"}), 404
        return jsonify({
            "id": u.id,
            "nome": u.nome,
            "email": u.email,
            "setor": u.setor
        }), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

def excluir_usuario(id):
    try:
        sucesso, msg = UsuarioService.excluir_usuario(id)
        if not sucesso:
            return jsonify({"erro": msg}), 404
        return jsonify({"mensagem": msg}), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

def listar_chamados_usuario(id):
    chamados = ChamadoService.listar_por_usuario(id)
    lista_json = []
    for c in chamados:
        lista_json.append({
            "id": c.id,
            "titulo": c.titulo,
            "descricao": c.descricao,
            "prioridade": c.prioridade,
            "status": c.status,
            "tecnico": c.tecnico,
            "data_abertura": c.data_abertura,
            "usuario_id": c.usuario_id
        })
    return jsonify(lista_json), 200
