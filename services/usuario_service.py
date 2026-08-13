from repositories.usuario_repository import UsuarioRepository
from models.usuario import Usuario

class UsuarioService:
    @staticmethod
    def listar_todos():
        return UsuarioRepository.get_all()

    @staticmethod
    def criar_usuario(dados):
        if not dados.get('nome') or not dados.get('email'):
            raise ValueError("Nome e E-mail são obrigatórios.")
        
        if UsuarioRepository.get_by_email(dados['email']):
            raise ValueError("E-mail já cadastrado.")

        novo_usuario = Usuario(
            nome=dados['nome'],
            email=dados['email'],
            setor=dados.get('setor')
        )
        return UsuarioRepository.save(novo_usuario)

    @staticmethod
    def atualizar_usuario(usuario_id, dados):
        usuario = UsuarioRepository.get_by_id(usuario_id)
        if not usuario:
            return None
        
        if 'email' in dados and dados['email'] != usuario.email:
            if UsuarioRepository.get_by_email(dados['email']):
                raise ValueError("E-mail já está em uso por outro usuário.")
            usuario.email = dados['email']
            
        usuario.nome = dados.get('nome', usuario.nome)
        usuario.setor = dados.get('setor', usuario.setor)
        
        return UsuarioRepository.save(usuario)

    @staticmethod
    def excluir_usuario(usuario_id):
        usuario = UsuarioRepository.get_by_id(usuario_id)
        if not usuario:
            return False, "Usuário não encontrado."
        
        if len(usuario.chamados) > 0:
            raise ValueError("Não é permitido excluir um usuário que possua chamados cadastrados.")
        
        UsuarioRepository.delete(usuario)
        return True, "Usuário excluído com sucesso."
