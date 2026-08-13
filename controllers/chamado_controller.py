from flask import jsonify, request
from services.chamado_service import ChamadoService

def listar_chamados():
    chamados = ChamadoService.listar_todos()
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

def criar_chamado():
    dados = request.get_json()
    try:
        c = ChamadoService.criar_chamado(dados)
        return jsonify({
            "id": c.id,
            "titulo": c.titulo,
            "descricao": c.descricao,
            "prioridade": c.prioridade,
            "status": c.status,
            "tecnico": c.tecnico,
            "data_abertura": c.data_abertura,
            "usuario_id": c.usuario_id
        }), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

def atualizar_chamado(id):
    dados = request.get_json()
    c = ChamadoService.atualizar_chamado(id, dados)
    if not c:
        return jsonify({"erro": "Chamado não encontrado"}), 404
    return jsonify({
        "id": c.id,
        "titulo": c.titulo,
        "descricao": c.descricao,
        "prioridade": c.prioridade,
        "status": c.status,
        "tecnico": c.tecnico,
        "data_abertura": c.data_abertura,
        "usuario_id": c.usuario_id
    }), 200

def excluir_chamado(id):
    sucesso = ChamadoService.excluir_chamado(id)
    if not sucesso:
        return jsonify({"erro": "Chamado não encontrado"}), 404
    return jsonify({"mensagem": "Chamado removido com sucesso"}), 200

def iniciar_chamado(id):
    try:
        c, erro = ChamadoService.iniciar_chamado(id)
        if erro:
            return jsonify({"erro": erro}), 404
        return jsonify({
            "id": c.id,
            "titulo": c.titulo,
            "descricao": c.descricao,
            "prioridade": c.prioridade,
            "status": c.status,
            "tecnico": c.tecnico,
            "data_abertura": c.data_abertura,
            "usuario_id": c.usuario_id
        }), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

def Black_encerrar_chamado(id):
    try:
        c, erro = ChamadoService.encerrar_chamado(id)
        if erro:
            return jsonify({"erro": erro}), 404
        return jsonify({
            "id": c.id,
            "titulo": c.titulo,
            "descricao": c.descricao,
            "prioridade": c.prioridade,
            "status": c.status,
            "tecnico": c.tecnico,
            "data_abertura": c.data_abertura,
            "usuario_id": c.usuario_id
        }), 200
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

def listar_abertos():
    chamados = ChamadoService.listar_abertos()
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

def listar_alta_prioridade():
    chamados = ChamadoService.listar_alta_prioridade()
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

def obter_estatisticas():
    estatisticas = ChamadoService.obter_estatisticas()
    return jsonify(estatisticas), 200
