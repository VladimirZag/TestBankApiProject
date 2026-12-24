import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def user_with_account(api_manager: ApiManager, create_user_request: CreateUserRequest):
    account = api_manager.user_steps.create_account(create_user_request)
    return account
