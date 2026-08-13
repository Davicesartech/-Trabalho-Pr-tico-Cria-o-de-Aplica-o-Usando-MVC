# -Trabalho-Pr-tico-Cria-o-de-Aplica-o-Usando-MVC
# Sistema de Helpdesk API 🛠️

A aplicação foi construída em (Controllers, Services, Repositories e Models) para garantir a separação de responsabilidades, modularidade e facilidade de manutenção.


## 📁 Estrutura do Projeto

O projeto está organizado da seguinte forma:

```text
helpdesk/
├── controllers/
│   ├── usuario_controller.py
│   └── chamado_controller.py
├── services/
│   ├── usuario_service.py
│   └── chamado_service.py
├── repositories/
│   ├── usuario_repository.py
│   └── chamado_repository.py
├── models/
│   ├── usuario.py
│   └── chamado.py
├── database.py
├── app.py
└── README.md
```

---

## 🚀 Como Executar o Projeto

Siga os passos abaixo para configurar o ambiente e executar a API localmente.

### 1. Pré-requisitos
Certifique-se de ter o **Python 3.8+** instalado em sua máquina.

### 2. Clonar ou Acessar o Diretório
Navegue até a pasta raiz do projeto onde se encontra o arquivo `app.py`:
```bash
cd caminho/para/helpdesk
```

### 3. Criar e Ativar um Ambiente Virtual (Recomendado)
Para isolar as dependências do projeto:

* **No Windows:**
  ```bash
  python -m venv venv
  venv\Scripts\activate
  ```
* **No Linux/macOS:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### 4. Instalar as Dependências
Instale os pacotes necessários utilizando o `pip`:
```bash
pip install Flask Flask-SQLAlchemy
```

### 5. Executar a Aplicação
Inicie o servidor de desenvolvimento do Flask:
```bash
python app.py
```
O servidor iniciará por padrão no endereço: `http://127.0.0`

*Nota: O banco de dados SQLite (`helpdesk.db` ou equivalente configurado no seu `database.py`) será criado automaticamente na primeira execução da API.*

---

## 🧬 Regras de Negócio Implementadas

A API valida estritamente as seguintes regras antes de persistir os dados:
* **Usuários:** Nome e E-mail obrigatórios; e-mails devem ser únicos; proibido excluir usuários que possuam chamados vinculados.
* **Chamados:** Título (mín. 5 caracteres) e Descrição (mín. 10 caracteres) obrigatórios; vínculo obrigatório a um usuário existente; prioridades aceitas: `Baixa`, `Média`, `Alta`.
* **Trava de Segurança:** Um usuário não pode ter mais de 5 chamados abertos com prioridade `Alta`.
* **Fluxo de Status:** O status inicial é sempre `Aberto`. As transições permitidas são exclusivamente: `Aberto` ➔ `Em atendimento` ➔ `Encerrado`. Qualquer outra tentativa de mudança de status retornará um erro.

---

## 🗺️ Endpoints da API

### Usuários (`/usuarios`)
* `GET /usuarios` - Lista todos os usuários.
* `POST /usuarios` - Cadastra um novo usuário.
* `PUT /usuarios/<id>` - Atualiza os dados de um usuário existente.
* `DELETE /usuarios/<id>` - Remove um usuário (caso não tenha chamados).
* `GET /usuarios/<id>/chamados` - Lista todos os chamados de um usuário específico.

### Chamados (`/chamados`)
* `GET /chamados` - Lista todos os chamados do sistema.
* `POST /chamados` - Registra um novo chamado (Status inicial: `Aberto`).
* `PUT /chamados/<id>` - Atualiza as informações básicas de um chamado.
* `DELETE /chamados/<id>` - Remove um chamado do sistema.
* `PATCH /chamados/<id>/iniciar` - Altera o status do chamado para `Em atendimento`.
* `PATCH /chamados/<id>/encerrar` - Altera o status do chamado para `Encerrado`.
* `GET /chamados/abertos` - Filtra e lista apenas chamados com status `Aberto`.
* `GET /chamados/prioridade/alta` - Filtra e lista apenas chamados com prioridade `Alta`.

### Estatísticas (`/estatisticas`)
* `GET /estatisticas` - Retorna o resumo numérico do sistema.
  * *Exemplo de Resposta:*
    ```json
    {
      "usuarios": 15,
      "chamados": 48,
      "abertos": 10,
      "em_atendimento": 8,
      "encerrados": 30
    }
    ```

---
Desenvolvido como atividade prática para a disciplina de Arquitetura de Software.
