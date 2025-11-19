from fastapi import FastAPI, Header, Request
from fastapi.responses import JSONResponse

from app.models import Signin_model, Signup_model
from app.validators import validate_data
from app.storage import file_lock, save_user, load_users
from app.security import hash_password, create_jwt_token, verify_jwt_token

app = FastAPI()





@app.post("/signup")
def signup(data: Signup_model):
    error=validate_data(data)
    if error:
        return JSONResponse(
            status_code=400,
            content={"result": False, "message": "fields can't be empty"},
        )
    
    with file_lock:
        users=load_users()

        if data.username in users:
            return JSONResponse(
                status_code=400,
                content={"result": False, "message": "username already exists"},
            )
        
        hashed=hash_password(data.password)


        users[data.username]={
           "username": data.username,
            "fname": data.fname,
            "lname": data.lname,
            "password": hashed,
        }
        save_user(users)

    return JSONResponse(
        status_code=200,
        content={
            "result": True,
            "message": "SignUp success. Please proceed to Signin",
        },
    )   









@app.post("/signin")
def signin(data:Signin_model):
    with file_lock:
        users=load_users()

    user= users.get(data.username)    
    if not user:
        return JSONResponse(
            status_code=401,
            content={"result": False, "message": "fields can't be empty"},
        )
    
    hashed_input=hash_password(data.password)
    if hashed_input != user["password"]:
        return JSONResponse(
            status_code=401,
            content={"result": False, "message": "Invalid username/password"},
        )
    

    token_data={
        "username": user["username"],
        "fname":user["fname"]
    }

    token=create_jwt_token(token_data)
    return JSONResponse(
        status_code=200,
        content={
            "result": True,
            "jwt": token,
            "message": "Log In Successful",
        },
    )


@app.get("/user/me")
def get_me(authorization: str = Header(default=None, alias="Authorization")):
    if not authorization:
        return JSONResponse(
            status_code=401,
            content={"result": False, "message": "Please provide a JWT token"},
        )
    
    token=authorization.strip()

    if token.lower().startswith("bearer "):
        token = token[7:].strip()

    try:
        decode=verify_jwt_token(token)

    except Exception:
        return JSONResponse(
            status_code=401,
            content={"result": False, "message": "JWT Verification Failed"},
        )
    
    username= decode.get("username")
    if not username:
        return JSONResponse(
            status_code=401,
            content={"result": False, "message": "JWT Verification Failed"},
        )
    with file_lock:
        users=load_users()

    user=users.get(username)
    if not user:
        return JSONResponse(
            status_code=401,
            content={"result": False, "message": "JWT Verification Failed"},
        )
    
    return JSONResponse(
        status_code=200,
        content={
            "result": True,
            "data": {
               
                "fname": user["fname"],
                "lname": user["lname"],
                "password": user["password"],  
            },
        },
    )





