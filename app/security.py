import hashlib
import jwt

JWT_SECRET = "super-secret-key"
JWT_ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def create_jwt_token(token_data: dict) -> str:
    return jwt.encode(token_data, JWT_SECRET, algorithm=JWT_ALGORITHM)


def verify_jwt_token(token_data: str) -> dict:
    return jwt.decode(token_data, JWT_SECRET, algorithms=[JWT_ALGORITHM])
