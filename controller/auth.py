from fastapi import APIRouter
from services.auth import AuthService

auth_router = APIRouter(prefix = "/auth")
auth_service = AuthService()

@auth_router.post("/login")
def login():
    response = auth_service.login()
    return {"message": response}


@auth_router.post("/signup")
def login():
    response = auth_service.signup()
    return {"message": response}

@auth_router.post("/logout")
def login():
    response = auth_service.logout()
    return {"message": response}