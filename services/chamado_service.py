from repositories.chamado_repository import ChamadoRepository
from repositories.usuario_repository import UsuarioRepository
from models.chamado import Chamado
from datetime import datetime

class ChamadoService:
    @staticmethod
    def listar_todos():
        return ChamadoRepository.get_all()

    @staticmethod
    def criar_chamado(dados):
        titulo = dados.get('titulo', '')
        descricao = dados.get('descricao', '')
        usuario_id = dados.get('usuario_id')
        prioridade = dados.get('prioridade')

        if not titulo or len(titulo) < 5:
            raise ValueError("Título obrigatório e deve possuir pelo menos 5 caracteres.")
        if not descricao or len(descricao) < 10:
            raise ValueError("Descrição deve possuir pelo menos 10 caracteres.")
        if prioridade not in ["Baixa", "Média", "Alta"]:
            raise ValueError("Prioridade deve ser 'Baixa', 'Média' ou 'Alta'.")

        if not usuario_id or not UsuarioRepository.get_by_id(usuario_id):
            raise ValueError("O chamado deve estar vinculado a um usuário existente.")

        if prioridade == "Alta":
            ativos_alta = ChamadoRepository.count_ativos_alta_por_usuario(usuario_id)
            if ativos_alta >= 5:
                raise ValueError("Um usuário não pode possuir mais de cinco chamados com prioridade Alta não encerrados.")

        data_texto = str(datetime.now())[:19]

        novo_chamado = Chamado(
            titulo=titulo,
            descricao=descricao,
            prioridade=prioridade,
            status="Aberto",
            tecnico=dados.get('tecnico'),
            data_abertura=data_texto,
            usuario_id=usuario_id
        )
        return ChamadoRepository.save(novo_chamado)

    @staticmethod
    def atualizar_chamado(chamado_id, dados):
        chamado = ChamadoRepository.get_by_id(chamado_id)
        if not chamado:
            return None

        chamado.titulo = dados.get('titulo', chamado.titulo)
        chamado.descricao = dados.get('descricao', chamado.descricao)
        chamado.tecnico = dados.get('tecnico', chamado.tecnico)
        return ChamadoRepository.save(chamado)

    @staticmethod
    def excluir_chamado(chamado_id):
        chamado = ChamadoRepository.get_by_id(chamado_id)
        if not chamado:
            return False
        ChamadoRepository.delete(chamado)
        return True

    @staticmethod
    def listar_por_usuario(usuario_id):
        return ChamadoRepository.get_by_usuario(usuario_id)

    @staticmethod
    def listar_abertos():
        return ChamadoRepository.get_by_status("Aberto")

    @staticmethod
    def listar_alta_prioridade():
        return ChamadoRepository.get_by_prioridade("Alta")

    @staticmethod
    def iniciar_chamado(chamado_id):
        chamado = ChamadoRepository.get_by_id(chamado_id)
        if not chamado:
            return None, "Chamado não encontrado."
        if chamado.status != "Aberto":
            raise ValueError("Transição não permitida. O chamado precisa estar em status 'Aberto'.")
        
        chamado.status = "Em atendimento"
        return ChamadoRepository.save(chamado), None

    @staticmethod
    def encerrar_chamado(chamado_id):
        chamado = ChamadoRepository.get_by_id(chamado_id)
        if not chamado:
            return None, "Chamado não encontrado."
        if chamado.status != "Em atendimento":
            raise ValueError("Transição não permitida. Apenas chamados 'Em atendimento' podem ser encerrados.")
        
        chamado.status = "Encerrado"
        return ChamadoRepository.save(chamado), None

    @staticmethod
    def obter_estatisticas():
        return {
            "usuarios": UsuarioRepository.count(),
            "chamados": ChamadoRepository.count_all(),
            "abertos": ChamadoRepository.count_by_status("Aberto"),
            "em_atendimento": ChamadoRepository.count_by_status("Em atendimento"),
            "encerrados": ChamadoRepository.count_by_status("Encerrado")
        }
