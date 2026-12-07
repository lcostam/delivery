from typing import List, Optional

from pydantic import BaseModel

#bom para garantir a integridade

class UsuarioSchema(BaseModel):
    nome: str
    email: str
    senha: str
    contato: str
    ativo: Optional[bool]
    admin: Optional[bool]


    class Config:
        from_attributes = True

class PedidoSchema(BaseModel):
    id_usuario: int

    class Config:
        from_attributes = True

class LoginSchema(BaseModel):
    email: str
    senha: str

    class Config:
        from_attributes = True


class ItemPedidoSchema(BaseModel):
    quantidade: int
    sabor: str
    tamanho: str
    preco_unitario: float
    pedido: int

    class Config:
        from_attributes = True

class ItemPedidosView(BaseModel):
    pass

class PedidosView(BaseModel):
    id: int
    status: str
    preco: float |None = None
    itens: List[ItemPedidoSchema]

    class Config:
        from_attributes = True