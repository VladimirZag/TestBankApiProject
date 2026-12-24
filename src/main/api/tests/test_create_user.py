import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.user_crud import UserCrudDb
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.api
class TestCreateUser:
    # позитивыне тесты
    @pytest.mark.parametrize(
        "create_user_request",
        [RandomModelGenerator.generate(CreateUserRequest)],
    )
    def test_create_user_valid(self, api_manager: ApiManager, create_user_request: CreateUserRequest,
                               db_session: Session):
        response = api_manager.admin_steps.create_user(create_user_request)

        assert create_user_request.username == response.username, "Имя пользователся не совпадает с ответом от сервера"
        assert create_user_request.role == response.role, "Роль пользователся не совпадает с ответом от сервера"

        user_from_db = UserCrudDb.get_user_by_username(db_session, create_user_request.username)
        assert user_from_db is not None, "Созданного пользователя нет в БД"
        assert user_from_db.username == create_user_request.username, "Имя пользователся не совпадает с ответом от БД"

    # негативыне тесты
    @pytest.mark.parametrize(
        "username, password", [
            ("бфиф", "Password1!"),
            ("ab", "Password1!"),
            ("a_b!c<@", "Password1!"),
            ("Maxtest001", "Password1"),
            ("Maxtest002", "Password!"),
            ("Maxtest003", "PASSWORD1!"),
            ("Maxtest004", "password1!"),
            ("Maxtest005", "Paaad1!"),
            ("Maxtest006", "Pдвassword1!"),
        ]
    )
    def test_create_user_invalid(self, db_session: Session, username: str, password: str, api_manager: ApiManager):
        create_user_request_invalid = CreateUserRequest(username=username, password=password, role="ROLE_USER")
        api_manager.admin_steps.create_invalid_user(create_user_request_invalid)

        user_from_db = UserCrudDb.get_user_by_username(db_session, username)
        assert user_from_db is None, "Пользователь создан, ошибка"
