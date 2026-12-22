from http import HTTPStatus

import pytest
from sqlalchemy.orm import Session

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.db.models.account_table import Account
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.up_account_request import UpAccountRequest


@pytest.mark.api
class TestUpDeposit:
    def test_up_deposit_positive(self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session):
        account = api_manager.user_steps.create_account(create_user_request)
        amount = 1000
        response = api_manager.user_steps.up_account(
            create_user_request,
            UpAccountRequest(accountId=account.id, amount=amount),
        )
        db_response = db_session.query(Account).filter(Account.id == response.id).first()
        assert response.id == account.id
        assert response.balance == account.balance + amount
        assert db_response is not None
        assert db_response.id == response.id
        assert db_response.balance == response.balance

    def test_up_account_negative(
            self, api_manager: ApiManager, create_user_request: CreateUserRequest, db_session: Session
    ):
        account = api_manager.user_steps.create_account(create_user_request)
        amount = 999
        response = api_manager.user_steps.up_account_negative(
            create_user_request,
            UpAccountRequest(accountId=account.id, amount=amount),
        )
        assert response.status_code == HTTPStatus.BAD_REQUEST
        account_after = AccountCrudDb.get_account_by_id(db_session, account.id)
        assert account_after is not None
        assert account_after.balance == account.balance
