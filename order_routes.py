from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from dependencies import get_session, verificar_token
from models import ItensPedido, Pedido, Usuario
from schemas import ItemPedidoSchema, PedidoSchema, PedidosView

order_router = APIRouter(prefix = "/order", tags=["order"], dependencies=[Depends(verificar_token)])




@order_router.get("/")
async def orders():
    return {"message" : "Você acessou a rota de pedidos!"}

@order_router.post("/order")
async def create_order(usuario: Usuario = Depends(verificar_token), session: Session = Depends(get_session)):

    novo_pedido = Pedido(usuario=usuario.id)
    session.add(novo_pedido)
    session.commit()
    return {"message": f"Pedido cadastrado com sucesso. ID do pedido: {novo_pedido.id}", "code": 200}


@order_router.post("/cancelar/{id_pedido}")
async def cancelar_pedido(id_pedido: int, session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):
    #usuario .admin = true
    # ususario.id = pedido.id_usuario

    
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    
    if not pedido:
        raise HTTPException(status_code=400, detail = "Pedido não encontrado!")

    print(usuario.admin)
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores podem cancelar pedidos.")
    
    pedido.status = "CANCELADO"
    session.commit()
    return {
        "mensagem" : f"Pedido {pedido.id} cancelado com sucesso",
        "pedido" : pedido
    }

@order_router.get("/listar")
async def listar_pedidos(session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):
    
    if not usuario.admin:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores podem listar pedidos.")
    
    pedidos = session.query(Pedido).all()
    
    return {
        "pedidos" : pedidos
    }


@order_router.post("/add-item/{id_pedido}")
async def adicionar_item(id_pedido: int, item: ItemPedidoSchema, session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):
    
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()

    if not pedido:
        raise HTTPException(status_code=400, detail = "Pedido não encontrado!")
    
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores ou próprio usuário pode adicionar itens ao pedido.")

    item_pedido = ItensPedido(item.sabor, item.tamanho, item.quantidade, id_pedido, item.preco_unitario)

    session.add(item_pedido)
    pedido.calcular_preco()
    session.commit()
    return {
        "message" : "Item adicionado com sucesso",
        "item_id": item_pedido.id,
        "preco_pedido": pedido.preco

    }


@order_router.post("/remove-item/{id_item_pedido}")
async def remover_item(id_item_pedido: int, session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):
    
    item_pedido = session.query(ItensPedido).filter(ItensPedido.id == id_item_pedido).first()
    pedido = session.query(Pedido).filter(Pedido.id == item_pedido.pedido).first()
    if not item_pedido:
        raise HTTPException(status_code=400, detail = "Item do pedido não encontrado!")
    
    #pedido = session.query(Pedido).filter(Pedido.id == item_pedido.pedido_id).first()
    
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores ou próprio usuário pode remover itens do pedido.")

    
    
    session.delete(item_pedido)
    pedido.calcular_preco()
    session.commit()
    return {
        "message" : "Item removido com sucesso",
        "quantidade_itens": len(pedido.itens),
        "pedido" : pedido

    }


@order_router.post("/finalizar/{id_pedido}")
async def finalizar_pedido(id_pedido: int, session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):
    #usuario .admin = true
    # ususario.id = pedido.id_usuario

    
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    
    if not pedido:
        raise HTTPException(status_code=400, detail = "Pedido não encontrado!")

   
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores podem cancelar pedidos.")
    
    pedido.status = "FINALIZADO"
    session.commit()
    return {
        "mensagem" : f"Pedido {pedido.id} FINALIZADO com sucesso",
        "quantidade_itens" : len(pedido.itens),
        "pedido" : pedido
    }


@order_router.get("/detalhar/{id_pedido}", response_model=PedidosView)
async def detalhar_pedido(id_pedido: int, session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):
    #usuario .admin = true
    # ususario.id = pedido.id_usuario

    
    pedido = session.query(Pedido).filter(Pedido.id == id_pedido).first()
    
    if not pedido:
        raise HTTPException(status_code=400, detail = "Pedido não encontrado!")

   
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores podem cancelar pedidos.")
    
    return {
        "quantidade_itens" : len(pedido.itens),
        "pedido" : pedido
    }
    # return pedido


@order_router.get("/meus-pedidos/", response_model=List[PedidosView])
async def meus_pedidos(session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):
    #usuario .admin = true
    # ususario.id = pedido.id_usuario

    pedidos = session.query(Pedido).filter(Pedido.usuario == usuario.id).all()
    
    if not pedidos:
        raise HTTPException(status_code=400, detail = "Nenhum pedido encontrado!")

   
    # if not usuario.admin and usuario.id != pedido.usuario:
    #     raise HTTPException(status_code=403, detail="Acesso negado. Apenas administradores podem cancelar pedidos.")
    
    return pedidos
    # return {
    #     "quantidade_pedidos" : len(pedidos),
    #     "pedidos" : pedidos
    # }

