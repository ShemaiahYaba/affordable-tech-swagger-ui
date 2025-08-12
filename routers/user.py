from fastapi import APIRouter

router = APIRouter()

@router.post("/signup")
def signup(email: str, password: str, confirm_password: str):
    return {"message": "Signup endpoint hit"}

@router.post("/login")
def login(email: str, password: str):
    return {"message": "Login endpoint hit"}
