from typing import Any, List

from src.main.api.models.create_user_request import CreateUserRequest


class BaseSteps:
    def __init__(self, created_obj: List[Any]):
        self.created_obj = created_obj
