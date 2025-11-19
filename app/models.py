from pydantic import BaseModel

class Signup_model(BaseModel):
    username:str
    password:str
    fname:str
    lname:str

class Signin_model(BaseModel):
    username:str
    password:str    