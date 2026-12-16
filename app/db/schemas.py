# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from pydantic import BaseModel

class UserCreate(BaseModel):
    username:str
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str