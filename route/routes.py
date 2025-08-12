from fastapi import APIRouter, Depends, Response
from controller.auth_controller import register, login, refresh_token_endpoint, get_db
from schemas.user import UserCreate, UserLogin, Token

router = APIRouter()

router.add_api_route("/register", register, methods=["POST"], response_model=Token)
router.add_api_route("/login", login, methods=["POST"], response_model=Token)
router.add_api_route("/refresh", refresh_token_endpoint, methods=["POST"], response_model=Token)
