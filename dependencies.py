import jwt
from fastapi import Depends, HTTPException
from jwt.exceptions import InvalidTokenError
from sqlalchemy.orm import Session, sessionmaker

from main import ALGORITHM, SECRET_KEY, oauth2_schema
from models import Usuario, db


def get_session():
    Session = sessionmaker(bind=db)
    session = Session()
    try:
        yield session
    finally:
        session.close()



def verificar_token(token: str = Depends(oauth2_schema), session: Session = Depends(get_session)):
    try:
        info_dict = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        id_usuario = int(info_dict.get("sub")) 
        usuario = session.query(Usuario).filter(Usuario.id ==id_usuario).first()
    except InvalidTokenError as error:
         print(error)
         raise HTTPException(status_code = 401, detail = "Acesso Negado, verifique a validade do token")
    
    if not usuario:
        raise HTTPException(status_code = 401, detail = "Acesso Inválido")
    
    return usuario


