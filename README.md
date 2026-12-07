# API de Delivery de Pizza

Projeto de uma API REST criada com FastAPI para gerenciar usuários e pedidos de uma pizzaria. A API permite autenticação com token JWT, criação e consulta de pedidos, inclusão e remoção de itens e atualização do status do pedido.

## Tecnologias

- Python 3.12+
- FastAPI e Uvicorn
- SQLAlchemy com SQLite
- Alembic para migrações
- JWT e bcrypt para autenticação e senhas

## Requisitos

- Python 3.12 ou superior
- `pip`

## Configuração

1. Clone o repositório e entre na pasta do projeto.
2. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   No Windows PowerShell, use `\.venv\Scripts\Activate.ps1`.

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Crie um arquivo `.env` na raiz do projeto com as configurações abaixo. Use uma chave secreta própria e forte para `SECRET_KEY`:

   ```env
   SECRET_KEY=coloque_uma_chave_secreta_aqui
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

O banco SQLite é local e o arquivo do banco não deve ser enviado ao Git. As tabelas podem ser criadas/aplicadas com Alembic:

```bash
alembic upgrade head
```

## Executar

Na raiz do projeto, inicie a aplicação com:

```bash
uvicorn main:app --reload
```

A documentação interativa fica disponível em `http://127.0.0.1:8000/docs`.

## Rotas principais

As rotas de pedidos exigem autenticação Bearer. Consulte `/docs` para os parâmetros e modelos de cada operação.

| Método | Rota | Descrição |
| --- | --- | --- |
| `GET` | `/auth/` | Rota inicial de autenticação |
| `POST` | `/auth/login` | Autentica e retorna tokens |
| `POST` | `/auth/login-form` | Login compatível com formulário OAuth2 |
| `POST` | `/auth/register` | Cadastra usuário (requer administrador) |
| `POST` | `/order/order` | Cria pedido para o usuário autenticado |
| `GET` | `/order/meus-pedidos/` | Lista os pedidos do usuário autenticado |
| `POST` | `/order/add-item/{id_pedido}` | Adiciona item ao pedido |
| `POST` | `/order/remove-item/{id_item_pedido}` | Remove item do pedido |
| `POST` | `/order/finalizar/{id_pedido}` | Finaliza pedido |
| `POST` | `/order/cancelar/{id_pedido}` | Cancela pedido |

## Migrações

Para criar uma migração após alterar os modelos:

```bash
alembic revision --autogenerate -m "descricao da alteracao"
alembic upgrade head
```

