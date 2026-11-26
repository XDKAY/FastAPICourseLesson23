from fastapi import APIRouter

from application.src.core.schemes.user import UserResponseScheme
from application.src.dependencies.current_user import CurrentUserDep

router = APIRouter(tags=["User"])


@router.get("/protected_resource", response_model=UserResponseScheme)
def protected_resource_endpoint(current_user: CurrentUserDep):
    return current_user
