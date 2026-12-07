from functools import reduce

from sqlalchemy import (Boolean, Column, Float, ForeignKey, Integer, String,
                        create_engine)
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import relationship as relan

#alembic revision --autogenerate -m "Initial Migration"
#alembic upgrade head
#fiz alguma alteração no BD e quero gerar uma nova migração
#alembic revision --autogenerate -m "Alteração no BD"

# cria a conexão do seu banco
db = create_engine("sqlite:///database/banco.db")

# cria a do banco de dados
Base = declarative_base()



# criar as classes/tabelas do banco

class Usuario(Base):
    __tablename__ = "usuarios"  #padrão nome da classe tudo minusculo com 's' no final

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome =  Column("nome", String)
    email =  Column("email", String,  nullable= False)
    senha =  Column("senha", String)
    ativo =  Column("ativo", Boolean)
    admin =  Column("admin", Boolean, default=False)
    contato = Column("contato", String)
    
    #Vou iniciar o usuario, quais parametros sao obrigados ao criar o Usuario?
    def __init__(self, nome, email, senha, contato, ativo = True, admin = False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.contato = contato
        self.ativo = ativo
        self.admin = admin

class Pedido(Base):
    __tablename__ = "pedidos"  #padrão nome da classe tudo minusculo com 's' no final

    # STATUS_PEDIDOS = (
    #     # (CHAVE, VALOR)
    #     ("PENDENTE", "PENDENTE"),
    #     ("CANCELADO","CANCELADO"),
    #     ("FINALIZADO", "FINALIZADO")
    # )

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status  = Column("status", String)  #pendente, cancelado, finalizado
    usuario = Column("usuario", ForeignKey("usuarios.id"))
    preco = Column("preco", Float)
    itens =  relan("ItensPedido", cascade="all, delete")

    def __init__(self, usuario, status = "PENDENTE", preco = 0):
        self.usuario = usuario
        self.status = status
        self.preco = preco

    def calcular_preco(self):
        self.preco = sum((item.preco_unitario*item.quantidade) for item in self.itens)
        print(f"o pedido deveria ter opreco {self.preco} ")


class ItensPedido(Base):

    __tablename__ = "itens_pedido"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    quantidade = Column("quantidade", Integer)
    sabor = Column("sabor", String)
    tamanho =  Column("tamanho", String)
    preco_unitario =  Column("preco", Float)
    pedido = Column("pedido", ForeignKey("pedidos.id"))

    def __init__(self, sabor, tamanho, quantidade, pedido, preco_unitario):
            self.sabor = sabor
            self.tamanho = tamanho
            self.quantidade = quantidade
            self.pedido = pedido
            self.preco_unitario = preco_unitario


# executa a criação dos metadados do seu banco (cria efetivamente o BD)


