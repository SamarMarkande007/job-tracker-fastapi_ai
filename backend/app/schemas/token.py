from pydantic import BaseModel


# this is what we send back after a successful login
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


#this is what client sends to server
class RefreshRequest(BaseModel):
    refresh_token: str


#this is what we send to client
class AccessToken(BaseModel):
    access_token: str
    token_type: str = "bearer"
    