from datetime import datetime, timedelta, timezone

import jwt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from sqlalchemy.orm import Session

from dependencies import get_session, verificar_token
from main import (ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY,
                  bcrypt_context)
from models import Usuario
from schemas import LoginSchema, UsuarioSchema

auth_router = APIRouter(prefix = "/auth", tags=["auth"])


def token_create(id_usuario, duracao_token=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
    #jwt
    # id_usuario
    # data_expiracao
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    dict_info = {
        "sub": str(id_usuario),
        "exp": data_expiracao,
    }
    token = jwt.encode(dict_info, SECRET_KEY, algorithm=ALGORITHM)
    return token


def autenticar_usuario(email, senha, session):
    usuario = session.query(Usuario).filter(Usuario.email == email).first()

    if not usuario:
        return False
    elif not bcrypt_context.verify(senha, usuario.senha):
        return False
    
    return usuario

@auth_router.get("/")
async def home():
    """
    Essa é a rota padrão de autenticação do nosso sistema
    """
    return {"message" : "Você acessou a rota padrão de autenticação", "autenticado" : False}


@auth_router.post("/register")
async def register_user(usuario_schema: UsuarioSchema, session: Session = Depends(get_session), usuario: Usuario = Depends(verificar_token)):

    print(usuario.admin)
    if not usuario.admin:
        raise HTTPException(status_code=401, detail="Apenas administradores podem criar usuários!")
    
    usuario = session.query(Usuario).filter(Usuario.email == usuario_schema.email).first()

    if usuario:
        raise HTTPException(status_code = 400, detail = "Já existe um usuário com esse e-mail")
    else:
        print('vamos imprimir o ususario')
        print(usuario_schema)
        crypt_password = bcrypt_context.hash(usuario_schema.senha)
        new_user = Usuario(usuario_schema.nome, usuario_schema.email, crypt_password, usuario_schema.contato, admin = usuario_schema.admin )
        session.add(new_user)
        session.commit()
        return {"message": f"Usuário cadastrado com sucess {usuario_schema.email}!", "code": 200}


@auth_router.post("/login")
async def login(login_schema: LoginSchema, session: Session = Depends(get_session)):

    usuario = autenticar_usuario(login_schema.email, login_schema.senha, session)

    if not usuario:
        raise HTTPException(status_code = 400, detail = "Usuário não encontrado ou credenciais inválidas")
    else:
        access_token = token_create(usuario.id)
        refresh_token = token_create(usuario.id, duracao_token=timedelta(days=7))
        return {
                "access_token" : access_token,
                "refresh_token" : refresh_token,
                "token-type" : "Bearer"
        }


        #JWT Bearer   - {"Access-token": "Bearer meu_token"}

@auth_router.post("/login-form")
async def login_form(dados_form: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(get_session)):

    usuario = autenticar_usuario(dados_form.username, dados_form.password, session)

    if not usuario:
        raise HTTPException(status_code = 400, detail = "Usuário não encontrado ou credenciais inválidas")
    else:
        access_token = token_create(usuario.id)
        refresh_token = token_create(usuario.id, duracao_token=timedelta(days=7))
        return {
                "access_token" : access_token,
                "token-type" : "Bearer"
        }


        #JWT Bearer   - {"Access-token": "Bearer meu_token"}

@auth_router.get("/refresh")
async def use_refresh_token(usuario: Usuario = Depends(verificar_token)):

    access_token = token_create(usuario.id)
    return {
        "access_token" : access_token,
        "token-type" : "Bearer"
    }
